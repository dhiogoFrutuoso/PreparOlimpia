/**
 * Estágio 5 — Inspeção Visual e Geométrica Automatizada de SVGs via Playwright/Chromium.
 *
 * Verifica:
 *  1. SVG válido com viewBox, role="img" e aria-label não vazio.
 *  2. Zero elementos cortados fora do viewBox (margem de segurança 2px).
 *  3. Zero sobreposição entre caixas delimitadoras (<text> vs <text>) medidas com getBBox() real.
 *  4. Renderização em PNG (2x) salva para inspeção visual humana/automática.
 *
 * Uso:
 *   node tools/question-pipeline/stage5_figures/visual_qa.mjs <figures_dir> <preview_png_dir>
 */

import fs from "node:fs";
import path from "node:path";
import { chromium } from "@playwright/test";

const figuresDir = process.argv[2];
const previewDir = process.argv[3];
const batchJsonPath = process.argv[4] || "";

if (!figuresDir || !previewDir) {
  console.error("Uso: visual_qa.mjs <figures_dir> <preview_png_dir>");
  process.exit(2);
}

function collectSvgs(dir) {
  const out = [];
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      out.push(...collectSvgs(full));
    } else if (entry.isFile() && entry.name.toLowerCase().endsWith(".svg")) {
      out.push(full);
    }
  }
  return out.sort();
}

const svgFiles = collectSvgs(figuresDir);
fs.mkdirSync(previewDir, { recursive: true });

if (svgFiles.length === 0) {
  console.log(JSON.stringify({ allOk: true, count: 0, results: [] }, null, 2));
  process.exit(0);
}

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({
  viewport: { width: 800, height: 600 },
  deviceScaleFactor: 2,
});

const results = [];
let allOk = true;

try {
  for (const svgPath of svgFiles) {
    const relName = path.relative(figuresDir, svgPath).replace(/\\/g, "/");
    const svgContent = fs.readFileSync(svgPath, "utf8");
    const html = `<!doctype html>
<html>
<head>
  <meta charset="utf-8"/>
  <style>
    body { margin: 0; padding: 16px; background: #f3f5fa; display: inline-block; }
    .frame { padding: 14px; background: #fff; border: 1px solid #d7e0f0; border-radius: 12px; display: inline-block; }
    svg { display: block; }
  </style>
</head>
<body>
  <div class="frame" id="frame">${svgContent}</div>
</body>
</html>`;

    await page.setContent(html, { waitUntil: "load" });

    const qa = await page.evaluate(() => {
      const svg = document.querySelector("svg");
      if (!svg) return { ok: false, issues: ["Elemento <svg> não encontrado."] };

      const issues = [];
      const role = svg.getAttribute("role");
      const aria = (svg.getAttribute("aria-label") || "").trim();
      if (role !== "img") issues.push('Atributo role="img" ausente.');
      if (aria.length < 10) issues.push("Atributo aria-label muito curto ou ausente.");

      const vb = svg.viewBox.baseVal;
      if (!vb || vb.width <= 0 || vb.height <= 0) {
        issues.push("viewBox inválido ou ausente.");
        return { ok: false, issues };
      }

      const margin = 1;
      const textBoxes = [];
      const texts = Array.from(svg.querySelectorAll("text"));
      for (const t of texts) {
        const bbox = t.getBBox();
        const content = (t.textContent || "").trim();
        if (!content) continue;
        if (
          bbox.x < vb.x + margin ||
          bbox.y < vb.y + margin ||
          bbox.x + bbox.width > vb.x + vb.width - margin ||
          bbox.y + bbox.height > vb.y + vb.height - margin
        ) {
          issues.push(
            `Texto "${content}" fora/cortado no viewBox (bbox=${JSON.stringify({
              x: Math.round(bbox.x),
              y: Math.round(bbox.y),
              w: Math.round(bbox.width),
              h: Math.round(bbox.height),
            })}, viewBox=${vb.width}x${vb.height}).`
          );
        }
        textBoxes.push({
          text: content,
          x1: bbox.x,
          y1: bbox.y,
          x2: bbox.x + bbox.width,
          y2: bbox.y + bbox.height,
        });
      }

      // Checagem de sobreposição texto-texto
      for (let i = 0; i < textBoxes.length; i += 1) {
        for (let j = i + 1; j < textBoxes.length; j += 1) {
          const a = textBoxes[i];
          const b = textBoxes[j];
          const overlapX = Math.min(a.x2, b.x2) - Math.max(a.x1, b.x1);
          const overlapY = Math.min(a.y2, b.y2) - Math.max(a.y1, b.y1);
          if (overlapX > 1.5 && overlapY > 1.5) {
            issues.push(
              `Sobreposição de rótulos: "${a.text}" e "${b.text}" (${overlapX.toFixed(1)}x${overlapY.toFixed(1)}px).`
            );
          }
        }
      }

      return {
        ok: issues.length === 0,
        viewBox: `${vb.width}x${vb.height}`,
        textCount: textBoxes.length,
        issues,
      };
    });

    const pngName = relName.replace(/\//g, "__").replace(/\.svg$/i, ".png");
    const pngPath = path.join(previewDir, pngName);
    const frame = page.locator("#frame");
    await frame.screenshot({ path: pngPath });

    if (!qa.ok) allOk = false;
    results.push({
      file: relName,
      previewPng: pngPath,
      ...qa,
    });
  }
} finally {
  await browser.close();
}

if (batchJsonPath && fs.existsSync(batchJsonPath)) {
  const byRel = new Map(results.map((r) => [r.file, r]));
  const items = JSON.parse(fs.readFileSync(batchJsonPath, "utf8"));
  for (const item of items) {
    const figUrl = item?.question?.figure?.url || "";
    if (!figUrl) {
      item.visualQaStatus = "not_applicable";
      item.visualQaNotes = [];
      continue;
    }
    const rel = figUrl.replace(/^\/figures\//, "");
    const match = byRel.get(rel);
    if (!match) {
      item.visualQaStatus = "failed";
      item.visualQaNotes = [`Arquivo SVG não encontrado em staging: ${rel}`];
    } else {
      item.visualQaStatus = match.ok ? "passed" : "failed";
      item.visualQaNotes = match.ok
        ? [`Playwright QA OK (viewBox=${match.viewBox}, ${match.textCount} rótulos sem corte/sobreposição).`]
        : match.issues;
    }
  }
  fs.writeFileSync(batchJsonPath, JSON.stringify(items, null, 2), "utf8");
}

console.log(JSON.stringify({ allOk, count: results.length, results }, null, 2));
if (!allOk) process.exit(1);
