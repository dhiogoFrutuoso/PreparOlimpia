"""Estágio 1 — Ingestão do Corpus Oficial (Zona Restrita) e Inicialização do Checkpoint.

- Lê exclusivamente em modo leitura as coleções `examquestiontags` (4.259) e `pastexams` (479)
  do MongoDB.
- Inicializa/atualiza `.pipeline-work/checkpoint.json` com todos os 4.259 slots das 7 olimpíadas.
- Baixa em cache local (`.pipeline-work/01_official_restricted/pdfs/`) PDFs oficiais públicos
  e extrai blocos de questões via PyMuPDF (`pymupdf`) para alimentar:
    (a) a geração de Fichas Abstratas (Estágio 2);
    (b) o corpus oficial da Auditoria Anti-Plágio Global 1-vs-Todas (Estágio 6).
- NUNCA altera dados no MongoDB nem grava texto oficial fora de `.pipeline-work/01_official_restricted/`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Optional

import pymupdf
import requests

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.checkpoint import CheckpointManager, WORK_DIR, build_official_ref_id
from common.db import get_database, get_mongo_client

RESTRICTED_DIR = WORK_DIR / "01_official_restricted"
PDF_CACHE_DIR = RESTRICTED_DIR / "pdfs"
OFFICIAL_TAGS_PATH = RESTRICTED_DIR / "official_tags.jsonl"
OFFICIAL_PDF_TEXTS_PATH = RESTRICTED_DIR / "official_pdf_questions.jsonl"
OFFICIAL_CORPUS_PATH = RESTRICTED_DIR / "official_corpus.jsonl"
PDF_MANIFEST_PATH = RESTRICTED_DIR / "pdf_manifest.json"

GDRIVE_ID_RE = re.compile(r"/file/d/([a-zA-Z0-9_-]+)|[?&]id=([a-zA-Z0-9_-]+)")
QUESTION_SPLIT_RE = re.compile(
    r"(?:^|\n)\s*(?:QUEST[ÃA]O\s+0?(\d{1,2})\b|PROBLEMA\s+0?(\d{1,2})\b|(\d{1,2})\s*[.)\-–—]\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9(\"“«]))",
    re.IGNORECASE,
)


def normalize_download_url(url: str) -> Optional[str]:
    u = (url or "").strip()
    if not u:
        return None
    if "drive.google.com" in u:
        m = GDRIVE_ID_RE.search(u)
        if not m:
            return None
        file_id = m.group(1) or m.group(2)
        return f"https://drive.google.com/uc?export=download&id={file_id}"
    if re.search(r"\.pdf(\?|$)", u, re.IGNORECASE):
        return u
    return None


def url_cache_filename(url: str, olympiad: str, year: int) -> Path:
    digest = hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]
    return PDF_CACHE_DIR / olympiad / f"{year}_{digest}.pdf"


def download_pdf(url: str, dest: Path, timeout: int = 25) -> tuple[bool, str]:
    if dest.exists() and dest.stat().st_size > 1024:
        with dest.open("rb") as fh:
            if fh.read(5) == b"%PDF-":
                return True, "cached"

    dl_url = normalize_download_url(url)
    if not dl_url:
        return False, "not_direct_pdf"

    dest.parent.mkdir(parents=True, exist_ok=True)
    origin_m = re.match(r"^(https?://[^/]+)", dl_url)
    referer = f"{origin_m.group(1)}/" if origin_m else ""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
        ),
        "Accept": "application/pdf,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
    }
    if referer and "drive.google.com" not in dl_url:
        headers["Referer"] = referer

    try:
        session = requests.Session()
        resp = session.get(dl_url, headers=headers, timeout=timeout, allow_redirects=True)
        if resp.status_code != 200:
            return False, f"http_{resp.status_code}"

        content = resp.content
        # Google Drive interstitial confirmation handling for larger PDFs
        if not content.startswith(b"%PDF-") and "drive.google.com" in dl_url:
            text_html = content.decode("utf-8", errors="ignore")
            confirm_m = re.search(r'name="confirm"\s+value="([^"]+)"', text_html)
            uuid_m = re.search(r'name="uuid"\s+value="([^"]+)"', text_html)
            id_m = re.search(r'name="id"\s+value="([^"]+)"', text_html)
            if confirm_m and id_m:
                params = {
                    "id": id_m.group(1),
                    "export": "download",
                    "confirm": confirm_m.group(1),
                }
                if uuid_m:
                    params["uuid"] = uuid_m.group(1)
                resp2 = session.get(
                    "https://drive.usercontent.google.com/download",
                    params=params,
                    headers=headers,
                    timeout=timeout,
                )
                if resp2.status_code == 200:
                    content = resp2.content

        if not content.startswith(b"%PDF-"):
            return False, "non_pdf_response"

        dest.write_bytes(content)
        return True, "downloaded"
    except Exception as exc:
        return False, f"error:{type(exc).__name__}"


def extract_questions_from_pdf(pdf_path: Path) -> tuple[str, dict[int, str]]:
    """Extrai texto completo e segmentos por número de questão usando PyMuPDF."""
    doc = pymupdf.open(pdf_path)
    pages_text: list[str] = []
    try:
        for page in doc:
            txt = page.get_text("text") or ""
            if txt.strip():
                pages_text.append(txt)
    finally:
        doc.close()

    full_text = "\n".join(pages_text)
    cleaned = re.sub(r"[ \t]+", " ", full_text)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()

    matches = list(QUESTION_SPLIT_RE.finditer(cleaned))
    by_number: dict[int, str] = {}
    for idx, m in enumerate(matches):
        num_str = m.group(1) or m.group(2) or m.group(3)
        if not num_str:
            continue
        q_num = int(num_str)
        if q_num < 1 or q_num > 40:
            continue
        start = m.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(cleaned)
        chunk = cleaned[start:end].strip()
        if len(chunk) >= 40 and (q_num not in by_number or len(chunk) > len(by_number[q_num])):
            by_number[q_num] = chunk[:4000]

    return cleaned, by_number


def run_extraction(
    max_pdfs_per_olympiad: int = 8,
    priority_ref_ids: Optional[set[str]] = None,
    workers: int = 4,
) -> dict[str, Any]:
    RESTRICTED_DIR.mkdir(parents=True, exist_ok=True)
    PDF_CACHE_DIR.mkdir(parents=True, exist_ok=True)

    client = get_mongo_client()
    try:
        db = get_database(client)
        tags = list(
            db["examquestiontags"]
            .find({"published": True})
            .sort([("olympiad", 1), ("year", -1), ("phase", 1), ("level", 1), ("questionNumber", 1)])
        )
    finally:
        client.close()

    # 1. Inicializa/atualiza checkpoint com TODOS os 4.259 slots oficiais
    ckpt = CheckpointManager()
    sync_stats = ckpt.sync_from_official_tags(tags)

    # 2. Salva official_tags.jsonl na Zona Restrita
    with OFFICIAL_TAGS_PATH.open("w", encoding="utf-8") as fh:
        for t in tags:
            ref_id = build_official_ref_id(t)
            rec = {
                "officialRefId": ref_id,
                "mongoId": str(t["_id"]),
                "olympiad": t["olympiad"],
                "area": t.get("area") or "matematica",
                "year": int(t["year"]),
                "phase": t.get("phase", "Fase Única"),
                "level": t["level"],
                "questionNumber": int(t["questionNumber"]),
                "title": t.get("title", ""),
                "summary": t.get("summary", ""),
                "topic": t["topic"],
                "subtopics": t.get("subtopics", []),
                "difficulty": t.get("difficulty", "medio"),
                "examPdfUrl": t.get("examPdfUrl", ""),
                "answerKeyUrl": t.get("answerKeyUrl", ""),
                "solutionUrl": t.get("solutionUrl", ""),
            }
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # 3. Seleciona PDFs únicos para download (priorizando priority_ref_ids + amostra recente por olimpíada)
    manifest: dict[str, Any] = {}
    if PDF_MANIFEST_PATH.exists():
        manifest = json.loads(PDF_MANIFEST_PATH.read_text(encoding="utf-8"))

    selected_urls: dict[str, dict[str, Any]] = {}
    counts_per_oly: dict[str, int] = {}

    if priority_ref_ids:
        for t in tags:
            ref_id = build_official_ref_id(t)
            url = t.get("examPdfUrl", "")
            if ref_id in priority_ref_ids and url and normalize_download_url(url):
                selected_urls[url] = {
                    "url": url,
                    "olympiad": t["olympiad"],
                    "year": int(t["year"]),
                    "level": t["level"],
                    "phase": t.get("phase", ""),
                }

    for t in tags:
        oly = t["olympiad"]
        url = t.get("examPdfUrl", "")
        if not url or url in selected_urls or not normalize_download_url(url):
            continue
        if max_pdfs_per_olympiad > 0 and counts_per_oly.get(oly, 0) >= max_pdfs_per_olympiad:
            continue
        selected_urls[url] = {
            "url": url,
            "olympiad": oly,
            "year": int(t["year"]),
            "level": t["level"],
            "phase": t.get("phase", ""),
        }
        counts_per_oly[oly] = counts_per_oly.get(oly, 0) + 1

    dl_results = {"downloaded": 0, "cached": 0, "failed": 0}

    def _worker(meta: dict[str, Any]) -> tuple[str, bool, str, Path]:
        dest = url_cache_filename(meta["url"], meta["olympiad"], meta["year"])
        ok, status = download_pdf(meta["url"], dest)
        return meta["url"], ok, status, dest

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = [ex.submit(_worker, meta) for meta in selected_urls.values()]
        for fut in as_completed(futures):
            url, ok, status, dest = fut.result()
            meta = selected_urls[url]
            manifest[url] = {
                **meta,
                "ok": ok,
                "status": status,
                "localPath": str(dest) if ok else "",
                "checkedAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            }
            if ok:
                dl_results["cached" if status == "cached" else "downloaded"] += 1
            else:
                dl_results["failed"] += 1

    PDF_MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    # 4. Extrai texto dos PDFs em cache e monta o corpus oficial consolidado (1-vs-Todas)
    pdf_cache_extracted: dict[str, tuple[str, dict[int, str]]] = {}
    for url, info in manifest.items():
        if not info.get("ok") or not info.get("localPath"):
            continue
        p = Path(info["localPath"])
        if not p.exists():
            continue
        try:
            pdf_cache_extracted[url] = extract_questions_from_pdf(p)
        except Exception:
            continue

    extracted_q_count = 0
    with OFFICIAL_CORPUS_PATH.open("w", encoding="utf-8") as corpus_fh, OFFICIAL_PDF_TEXTS_PATH.open(
        "w", encoding="utf-8"
    ) as pdf_fh:
        for t in tags:
            ref_id = build_official_ref_id(t)
            url = t.get("examPdfUrl", "")
            q_num = int(t["questionNumber"])
            pdf_text = ""
            if url in pdf_cache_extracted:
                full_txt, q_map = pdf_cache_extracted[url]
                pdf_text = q_map.get(q_num, "")
                if pdf_text:
                    extracted_q_count += 1
                    pdf_fh.write(
                        json.dumps(
                            {
                                "officialRefId": ref_id,
                                "olympiad": t["olympiad"],
                                "year": int(t["year"]),
                                "phase": t.get("phase", ""),
                                "level": t["level"],
                                "questionNumber": q_num,
                                "text": pdf_text,
                            },
                            ensure_ascii=False,
                        )
                        + "\n"
                    )

            meta_text = " ".join(
                part
                for part in [
                    t.get("title", ""),
                    t.get("summary", ""),
                    " ".join(t.get("subtopics", [])),
                ]
                if part
            ).strip()

            corpus_fh.write(
                json.dumps(
                    {
                        "id": ref_id,
                        "source": "official_pdf" if pdf_text else "official_tag",
                        "olympiad": t["olympiad"],
                        "year": int(t["year"]),
                        "level": t["level"],
                        "phase": t.get("phase", ""),
                        "topic": t["topic"],
                        "difficulty": t.get("difficulty", "medio"),
                        "text": pdf_text if pdf_text else meta_text,
                        "metaText": meta_text,
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )

        # Inclui também páginas/blocos extras de PDFs baixados cuja numeração não casou 1:1
        for url, (full_txt, q_map) in pdf_cache_extracted.items():
            info = manifest.get(url, {})
            if len(q_map) == 0 and len(full_txt) >= 120:
                chunks = [full_txt[i : i + 1500] for i in range(0, min(len(full_txt), 18000), 1500)]
                for idx, ch in enumerate(chunks, start=1):
                    corpus_fh.write(
                        json.dumps(
                            {
                                "id": f"{info.get('olympiad','pdf')}:{info.get('year',0)}:RAW:{idx}",
                                "source": "official_pdf",
                                "olympiad": info.get("olympiad", "unknown"),
                                "year": int(info.get("year", 0)),
                                "level": info.get("level", ""),
                                "phase": info.get("phase", ""),
                                "topic": "",
                                "difficulty": "",
                                "text": ch,
                                "metaText": "",
                            },
                            ensure_ascii=False,
                        )
                        + "\n"
                    )

    return {
        "checkpointSync": sync_stats,
        "pdfsAttempted": len(selected_urls),
        "pdfDownload": dl_results,
        "pdfsParsed": len(pdf_cache_extracted),
        "officialQuestionsWithPdfText": extracted_q_count,
        "totalOfficialTagsIndexed": len(tags),
        "checkpointSummary": ckpt.summary(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Estágio 1 — Ingestão do Corpus Oficial.")
    parser.add_argument(
        "--max-pdfs-per-olympiad",
        type=int,
        default=8,
        help="Máximo de PDFs novos a baixar por olimpíada (0 = todos).",
    )
    parser.add_argument(
        "--priority-refs",
        type=str,
        default="",
        help="Arquivo JSON com lista de officialRefIds prioritários para download de PDF.",
    )
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    priority: Optional[set[str]] = None
    if args.priority_refs:
        priority = set(json.loads(Path(args.priority_refs).read_text(encoding="utf-8")))

    stats = run_extraction(
        max_pdfs_per_olympiad=args.max_pdfs_per_olympiad,
        priority_ref_ids=priority,
        workers=args.workers,
    )
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
