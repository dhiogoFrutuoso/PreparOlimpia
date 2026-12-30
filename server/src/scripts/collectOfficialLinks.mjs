import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const OUT_FILE = path.resolve(__dirname, "../data/seeds/pastExams.json");
const CANGURU_FILE = path.resolve(__dirname, "../data/seeds/canguru.json");

const OBMEP_PORTAL = "https://www.obmep.org.br/provas.htm";
const OBM_PORTAL = "https://www.obm.org.br/como-se-preparar/provas-e-gabaritos/";
const MANDACARU_PORTAL = "https://olimpiadamandacaru.com.br/provas-anteriores/";
const OBA_PORTAL = "https://site.oba.org.br/provas-e-gabaritos";
const OBAFOG_REG_PORTAL = "https://site.oba.org.br/regulamento-oba-e-obafog";

function stripTags(html) {
  return html
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/gi, " ")
    .replace(/&amp;/gi, "&")
    .replace(/&quot;/gi, '"')
    .replace(/&#8211;|&ndash;/gi, "-")
    .replace(/&#8217;/gi, "'")
    .replace(/\s+/g, " ")
    .trim();
}

function keyOf(item) {
  return [item.olympiad, item.year, item.phase, item.level, item.variant || ""].join("|");
}

function upsertMap(map, item) {
  const k = keyOf(item);
  const existing = map.get(k);
  if (!existing) {
    map.set(k, item);
    return;
  }
  if (!existing.examPdfUrl && item.examPdfUrl) existing.examPdfUrl = item.examPdfUrl;
  if (!existing.answerKeyUrl && item.answerKeyUrl) existing.answerKeyUrl = item.answerKeyUrl;
  if (!existing.solutionUrl && item.solutionUrl) existing.solutionUrl = item.solutionUrl;
  if (!existing.edition && item.edition) existing.edition = item.edition;
}

async function fetchText(url) {
  const res = await fetch(url, {
    headers: { "User-Agent": "Mozilla/5.0 (compatible; PreparOlimpiaBot/1.0)" },
  });
  if (!res.ok) throw new Error(`HTTP ${res.status} for ${url}`);
  return await res.text();
}

async function collectObmep(map) {
  const home = await fetchText(OBMEP_PORTAL);
  const years = [...new Set([...home.matchAll(/provas-(\d{4})\.htm/g)].map((m) => Number(m[1])))].sort(
    (a, b) => b - a
  );
  console.log(`[OBMEP] Anos encontrados: ${years.length}`);

  for (const year of years) {
    let html;
    try {
      html = await fetchText(`https://www.obmep.org.br/provas-${year}.htm`);
    } catch (err) {
      console.warn(`[OBMEP] Falha em ${year}:`, err.message);
      continue;
    }

    const cleaned = html
      .replace(/<script[\s\S]*?<\/script>/gi, "")
      .replace(/<style[\s\S]*?<\/style>/gi, "");

    const tokens = [
      ...cleaned.matchAll(
        /<h2[^>]*>([\s\S]*?)<\/h2>|<div[^>]*class="[^"]*line-title[^"]*"[^>]*>([\s\S]*?)<\/div>|<a[^>]*href="(https?:\/\/drive\.google\.com\/[^"]+)"[^>]*>([\s\S]*?)<\/a>/gi
      ),
    ];

    let edition = "";
    let phase = "1ª Fase";
    let mode = ""; // "PROVA" | "SOLUCAO" | ""
    let currentLevel = "";
    let pairCount = new Map();
    let pendingExam = null;

    for (const m of tokens) {
      if (m[1] !== undefined) {
        const heading = stripTags(m[1]);
        if (/MIRIM/i.test(heading)) {
          edition = heading.split("-")[0]?.trim() || `OBMEP Mirim ${year}`;
          phase = /2[ªa]/i.test(heading) ? "2ª Fase (Mirim)" : "1ª Fase (Mirim)";
        } else {
          const edMatch = heading.match(/(\d+[ªa]\s*OBMEP)/i);
          edition = edMatch ? edMatch[1].replace(/\s+/g, " ") : `OBMEP ${year}`;
          phase = /2[ªa]/i.test(heading) ? "2ª Fase" : "1ª Fase";
        }
        mode = "";
        currentLevel = "";
        pairCount = new Map();
        pendingExam = null;
      } else if (m[2] !== undefined) {
        const title = stripTags(m[2]).toUpperCase();
        if (title === "PROVAS" || title === "PROVA") {
          mode = "PROVA";
        } else if (title.includes("SOLU")) {
          mode = "SOLUCAO";
        } else if (title.includes("NÍVEL 1") || title.includes("NIVEL 1")) {
          currentLevel = "Nível 1";
          mode = "PAIR";
        } else if (title.includes("NÍVEL 2") || title.includes("NIVEL 2")) {
          currentLevel = "Nível 2";
          mode = "PAIR";
        } else if (title.includes("NÍVEL 3") || title.includes("NIVEL 3")) {
          currentLevel = "Nível 3";
          mode = "PAIR";
        } else if (title.includes("MIRIM 1")) {
          currentLevel = "Mirim 1";
          mode = "PAIR";
        } else if (title.includes("MIRIM 2")) {
          currentLevel = "Mirim 2";
          mode = "PAIR";
        }
      } else if (m[3]) {
        const url = m[3].trim();
        const label = stripTags(m[4] || "").toUpperCase();

        if (mode === "PAIR" && currentLevel) {
          if (label.includes("PROVA")) {
            const nextIdx = (pairCount.get(currentLevel) || 0) + 1;
            pairCount.set(currentLevel, nextIdx);
            pendingExam = {
              olympiad: "obmep",
              year,
              edition,
              phase,
              level: currentLevel,
              variant: `Caderno ${nextIdx}`,
              examPdfUrl: url,
              answerKeyUrl: "",
              solutionUrl: "",
              officialPortalUrl: OBMEP_PORTAL,
            };
            upsertMap(map, pendingExam);
          } else if (label.includes("SOLU") && pendingExam && pendingExam.level === currentLevel) {
            pendingExam.solutionUrl = url;
            upsertMap(map, pendingExam);
          }
          continue;
        }

        let level = "";
        if (label.includes("NÍVEL 1") || label.includes("NIVEL 1")) level = "Nível 1";
        else if (label.includes("NÍVEL 2") || label.includes("NIVEL 2")) level = "Nível 2";
        else if (label.includes("NÍVEL 3") || label.includes("NIVEL 3")) level = "Nível 3";
        else if (label.includes("MIRIM 1")) level = "Mirim 1";
        else if (label.includes("MIRIM 2")) level = "Mirim 2";
        if (!level) continue;

        if (mode === "PROVA" || (!mode && !label.includes("SOLU"))) {
          upsertMap(map, {
            olympiad: "obmep",
            year,
            edition,
            phase,
            level,
            variant: "",
            examPdfUrl: url,
            answerKeyUrl: "",
            solutionUrl: "",
            officialPortalUrl: OBMEP_PORTAL,
          });
        } else if (mode === "SOLUCAO") {
          upsertMap(map, {
            olympiad: "obmep",
            year,
            edition,
            phase,
            level,
            variant: "",
            examPdfUrl: "",
            answerKeyUrl: "",
            solutionUrl: url,
            officialPortalUrl: OBMEP_PORTAL,
          });
        }
      }
    }
  }
}

async function collectMandacaru(map) {
  const html = (await fetchText(MANDACARU_PORTAL))
    .replace(/<script[\s\S]*?<\/script>/gi, "")
    .replace(/<style[\s\S]*?<\/style>/gi, "");

  const tokens = [
    ...html.matchAll(
      /<h[1-4][^>]*>([\s\S]*?)<\/h[1-4]>|<a[^>]*href="(https?:\/\/drive\.google\.com\/[^"]+)"[^>]*>([\s\S]*?)<\/a>/gi
    ),
  ];

  let currentYear = 0;
  let currentPhase = "";
  const sections = [];
  let active = null;

  for (const m of tokens) {
    if (m[1] !== undefined) {
      const hdr = stripTags(m[1]);
      const ym = hdr.match(/(20\d{2})/);
      if (ym) {
        currentYear = Number(ym[1]);
        currentPhase = /presencial/i.test(hdr) ? "Presencial" : /on-?line/i.test(hdr) ? "On-line" : "Fase Única";
        active = { year: currentYear, phase: currentPhase, exams: [], answerKeyUrl: "" };
        sections.push(active);
      }
    } else if (m[2] && active) {
      const url = m[2].trim();
      const label = stripTags(m[3] || "");
      if (/gabarito/i.test(label)) {
        active.answerKeyUrl = url;
      } else {
        let level = "";
        if (/caju[ií]na/i.test(label)) level = "Cajuína";
        else if (/luiz\s+gonzaga/i.test(label)) level = "Luiz Gonzaga";
        else if (/zumbi/i.test(label)) level = "Zumbi dos Palmares";
        else if (/lampi[aã]o/i.test(label)) level = "Lampião";
        if (level) {
          active.exams.push({ level, examPdfUrl: url });
        }
      }
    }
  }

  for (const sec of sections) {
    for (const ex of sec.exams) {
      upsertMap(map, {
        olympiad: "mandacaru",
        year: sec.year,
        edition: `Mandacaru ${sec.year}`,
        phase: sec.phase,
        level: ex.level,
        variant: "",
        examPdfUrl: ex.examPdfUrl,
        answerKeyUrl: sec.answerKeyUrl,
        solutionUrl: "",
        officialPortalUrl: MANDACARU_PORTAL,
      });
    }
  }
  console.log(`[Mandacaru] Seções processadas: ${sections.length}`);
}

async function collectObm(map) {
  const html = await fetchText(OBM_PORTAL);
  const links = [...html.matchAll(/<a[^>]*href="(https:\/\/www\.obm\.org\.br\/content\/uploads\/[^"]+\.pdf)"[^>]*>([\s\S]*?)<\/a>/gi)];
  let count = 0;

  for (const m of links) {
    const url = m[1].trim();
    const fname = url.split("/").pop() || "";
    const text = stripTags(m[2] || "");

    // Apenas provas nacionais da OBM (ignora internacionais como IMO, EGMO, Cone Sul, etc.)
    const isObmFile = /(?:^|[_-])obm(?:[_-]|\d)/i.test(fname) || /_OBM_/i.test(fname) || /OBM\d{4}/i.test(fname);
    if (!isObmFile) continue;
    if (/imom|ibero|cone|egmo|pagmo|ciim|omcplp|maio|igo|elon|jacob/i.test(fname)) continue;

    const yearMatch = (fname + " " + text).match(/(199\d|20[0-2]\d)/);
    if (!yearMatch) continue;
    const year = Number(yearMatch[1]);

    const phaseMatch = fname.match(/([123])[ªa]?[-_]?fase/i) || text.match(/([123])[ªa]\s*fase/i);
    const phase = phaseMatch ? `${phaseMatch[1]}ª Fase` : "Fase Única";

    let level = "";
    if (/nivel[-_]?1|_n1(?:_|\.)|n1_/i.test(fname) || /n[ií]vel\s*1/i.test(text)) level = "Nível 1";
    else if (/nivel[-_]?2|_n2(?:_|\.)|n2_/i.test(fname) || /n[ií]vel\s*2/i.test(text)) level = "Nível 2";
    else if (/nivel[-_]?3|_n3(?:_|\.)|n3_/i.test(fname) || /n[ií]vel\s*3/i.test(text)) level = "Nível 3";
    else if (/nivel[-_]?u|_nu(?:_|\.)|nu_|universit/i.test(fname) || /universit/i.test(text)) level = "Universitário";
    else if (/todos|n1.*n2.*n3|123u/i.test(fname)) level = "Todos os níveis";
    if (!level) level = "Geral";

    let variant = "";
    if (/dia[-_]?1/i.test(fname)) variant = "Dia 1";
    else if (/dia[-_]?2/i.test(fname)) variant = "Dia 2";

    const isAnswerKey = /gabarito/i.test(fname) || /gabarito/i.test(text);
    const isSolution = /solu[cç]/i.test(fname) || /solu[cç]/i.test(text);

    upsertMap(map, {
      olympiad: "obm",
      year,
      edition: `OBM ${year}`,
      phase,
      level,
      variant,
      examPdfUrl: isAnswerKey || isSolution ? "" : url,
      answerKeyUrl: isAnswerKey ? url : "",
      solutionUrl: isSolution ? url : "",
      officialPortalUrl: OBM_PORTAL,
    });
    count += 1;
  }
  console.log(`[OBM] Links nacionais processados: ${count}`);
}

async function collectOba(map) {
  const html = await fetchText(OBA_PORTAL);
  const pdfUrls = [
    ...new Set(
      [...html.matchAll(/https?:\/\/[^"'\s<>]+\.pdf/gi)].map((m) => m[0].trim())
    ),
  ];

  const ROMAN_TO_YEAR = {
    VII: 2004,
    VIII: 2005,
    IX: 2006,
    X: 2007,
    XI: 2008,
    XII: 2009,
    XIII: 2010,
    XIV: 2011,
    XV: 2012,
    XVI: 2013,
    XVII: 2014,
    XVIII: 2015,
    XIX: 2016,
    XX: 2017,
    XXI: 2018,
    XXII: 2019,
    XXIII: 2020,
    XXIV: 2021,
    XXV: 2022,
    XXVI: 2023,
    XXVII: 2024,
    XXVIII: 2025,
    XXIX: 2026,
  };

  let count = 0;
  for (const url of pdfUrls) {
    let decoded;
    try {
      decoded = decodeURIComponent(url);
    } catch {
      decoded = url;
    }
    const fileName = decoded.split("/").pop() || "";

    const isObafog = /obafog|mobfog|foguete/i.test(fileName);
    let year = 0;
    const yearMatch =
      fileName.match(/(199\d|20[0-2]\d)/) || decoded.match(/\/(199\d|20[0-2]\d)\//);
    if (yearMatch) {
      year = Number(yearMatch[1]);
    } else {
      const romanMatch = fileName.match(/\b(XXIX|XXVIII|XXVII|XXVI|XXV|XXIV|XXIII|XXII|XXI|XX|XIX|XVIII|XVII|XVI|XV|XIV|XIII|XII|XI|X|IX|VIII|VII)\s*OBA\b/i);
      if (romanMatch) {
        year = ROMAN_TO_YEAR[romanMatch[1].toUpperCase()] || 0;
      } else if (/_7oba\b/i.test(fileName)) {
        year = 2004;
      } else if (/_8_oba\b/i.test(fileName)) {
        year = 2005;
      }
    }
    if (!year) continue;

    const levelMatch =
      fileName.match(/n[ií]vel\s*[-_]?\s*([1-4])/i) ||
      fileName.match(/\bgab_n([1-4])_/i) ||
      fileName.match(/^([1-4])\s+PROVA\s+NIVEL/i);
    const level = levelMatch ? `Nível ${levelMatch[1]}` : "Geral";

    const isGabarito = /gabarito|\bgab_n/i.test(fileName);
    const isComentado = /comentad/i.test(fileName);
    const phase = /seletiva/i.test(fileName) ? "Seletiva" : "Fase Única";
    const edMatch = fileName.match(/(\d+)\s*[ªa°-]?\s*OBA/i);
    const edition = isObafog
      ? `OBAFOG ${year}`
      : edMatch
        ? `${edMatch[1]}ª OBA`
        : year >= 1998
          ? `${year - 1997}ª OBA`
          : `OBA ${year}`;

    upsertMap(map, {
      olympiad: isObafog ? "obafog" : "oba",
      year,
      edition,
      phase,
      level,
      variant: "",
      examPdfUrl: isGabarito ? "" : url,
      answerKeyUrl: isGabarito ? url : "",
      solutionUrl: isComentado ? url : "",
      officialPortalUrl: OBA_PORTAL,
    });
    count += 1;
  }
  console.log(`[OBA/OBAFOG] PDFs processados: ${count}`);
}

async function collectObafogRegulations(map) {
  const html = await fetchText(OBAFOG_REG_PORTAL);
  const pdfUrls = [
    ...new Set(
      [...html.matchAll(/https?:\/\/[^"'\s<>]+\.pdf/gi)].map((m) => m[0].trim())
    ),
  ];

  const MODEL_META = {
    1: { level: "Nível 1", variant: "Modelo 1 (Canudo / Ar)" },
    2: { level: "Nível 2", variant: "Modelo 2 (Papel / Ar)" },
    3: { level: "Nível 3", variant: "Modelo 3 (PET / Água e Ar)" },
    4: { level: "Nível 4", variant: "Modelo 4 (PET / Vinagre e Bicarbonato)" },
    5: { level: "Nível 4", variant: "Modelo 5 (Propulsão Sólida)" },
    6: { level: "Níveis 3, 4 e Superior", variant: "Modelo 6 (Multiestágio)" },
    7: { level: "Níveis 3, 4 e Superior", variant: "Modelo 7 (Paraquedas e Eletrônica)" },
  };

  let count = 0;
  for (const url of pdfUrls) {
    let decoded;
    try {
      decoded = decodeURIComponent(url.split("/").pop() || "");
    } catch {
      decoded = url.split("/").pop() || "";
    }
    const yearMatch = decoded.match(/(20[1-3]\d)/);
    const year = yearMatch ? Number(yearMatch[1]) : 2026;

    const modelMatch = decoded.match(/OBAFOG.*MODELO\s*(\d)/i);
    if (modelMatch) {
      const mNum = Number(modelMatch[1]);
      const meta = MODEL_META[mNum];
      if (!meta) continue;
      upsertMap(map, {
        olympiad: "obafog",
        year,
        edition: `${year - 2006}ª OBAFOG`,
        phase: "Regulamento",
        level: meta.level,
        variant: meta.variant,
        examPdfUrl: url,
        answerKeyUrl: "",
        solutionUrl: "",
        officialPortalUrl: OBAFOG_REG_PORTAL,
      });
      count += 1;
      continue;
    }

    if (/REGULAMENTO.*OBA/i.test(decoded) && !/OBAFOG/i.test(decoded)) {
      upsertMap(map, {
        olympiad: "oba",
        year,
        edition: `${year - 1997}ª OBA`,
        phase: "Regulamento",
        level: "Geral",
        variant: `Regulamento ${year}`,
        examPdfUrl: url,
        answerKeyUrl: "",
        solutionUrl: "",
        officialPortalUrl: OBAFOG_REG_PORTAL,
      });
      count += 1;
    } else if (/TUTORIAL/i.test(decoded)) {
      upsertMap(map, {
        olympiad: "obafog",
        year,
        edition: `${year - 2006}ª OBAFOG`,
        phase: "Guia / Tutorial",
        level: "Geral",
        variant: "Tutorial Resumido",
        examPdfUrl: url,
        answerKeyUrl: "",
        solutionUrl: "",
        officialPortalUrl: OBAFOG_REG_PORTAL,
      });
      count += 1;
    }
  }
  console.log(`[OBA/OBAFOG Regulamentos] PDFs processados: ${count}`);
}

async function collectCanguruFromFile(map) {
  try {
    const raw = JSON.parse(await fs.readFile(CANGURU_FILE, "utf8"));
    for (const item of raw) {
      upsertMap(map, item);
    }
    console.log(`[Canguru] Registros mesclados de canguru.json: ${raw.length}`);
  } catch {
    console.log("[Canguru] Nenhum arquivo canguru.json encontrado.");
  }
}

async function preserveCuratedOlympiads(map) {
  try {
    const existing = JSON.parse(await fs.readFile(OUT_FILE, "utf8"));
    let kept = 0;
    for (const item of existing) {
      if (item.olympiad === "cactus" || item.olympiad === "omif") {
        upsertMap(map, item);
        kept += 1;
      }
    }
    console.log(`[Cactus/OMIF] Registros curados preservados: ${kept}`);
  } catch {
    console.log("[Cactus/OMIF] Nenhum arquivo pastExams.json prévio encontrado.");
  }
}

async function main() {
  const map = new Map();
  await collectObmep(map);
  await collectMandacaru(map);
  await collectObm(map);
  await collectOba(map);
  await collectObafogRegulations(map);
  await collectCanguruFromFile(map);
  await preserveCuratedOlympiads(map);

  // Mantém apenas itens que têm pelo menos a URL da prova ou gabarito (se só tiver gabarito, usa como referência principal)
  const items = [];
  for (const raw of map.values()) {
    const examPdfUrl = raw.examPdfUrl || raw.answerKeyUrl || raw.solutionUrl;
    if (!examPdfUrl) continue;
    items.push({
      ...raw,
      examPdfUrl,
    });
  }

  items.sort((a, b) => {
    if (a.olympiad !== b.olympiad) return a.olympiad.localeCompare(b.olympiad);
    if (a.year !== b.year) return b.year - a.year;
    if (a.phase !== b.phase) return a.phase.localeCompare(b.phase, "pt-BR");
    if (a.level !== b.level) return a.level.localeCompare(b.level, "pt-BR", { numeric: true });
    return (a.variant || "").localeCompare(b.variant || "", "pt-BR", { numeric: true });
  });

  await fs.mkdir(path.dirname(OUT_FILE), { recursive: true });
  await fs.writeFile(OUT_FILE, JSON.stringify(items, null, 2) + "\n", "utf8");

  const byOlympiad = {};
  for (const it of items) {
    byOlympiad[it.olympiad] = (byOlympiad[it.olympiad] || 0) + 1;
  }
  console.log(`[Seed JSON] Salvo em ${OUT_FILE}`);
  console.log("[Seed JSON] Totais por olimpíada:", byOlympiad);
  console.log(`[Seed JSON] Total geral: ${items.length}`);
}

main().catch((err) => {
  console.error("[Collect] Erro:", err);
  process.exit(1);
});
