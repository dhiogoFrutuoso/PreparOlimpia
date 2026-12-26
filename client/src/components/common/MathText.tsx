import { Fragment, useLayoutEffect, useMemo, useRef, type ReactNode } from "react";
import katex from "katex";
import "katex/dist/katex.min.css";

interface MathSegment {
  kind: "text" | "inline" | "block";
  value: string;
}

const KATEX_BASE_OPTIONS = {
  output: "htmlAndMathml" as const,
  throwOnError: false,
  trust: false,
  strict: "ignore" as const,
  maxExpand: 500,
  maxSize: 10,
};

function findClosingInlineDollar(input: string, start: number): number {
  for (let i = start; i < input.length; i += 1) {
    const ch = input[i];
    if (ch === "\n") return -1;
    if (ch === "\\" && i + 1 < input.length) {
      i += 1;
      continue;
    }
    if (ch === "$") {
      const prev = input[i - 1];
      const next = input[i + 1];
      // Evita interpretar valores monetários (ex.: R$ 10 e R$ 20) como fórmula.
      if (/\s/.test(prev)) return -1;
      if (next !== undefined && /\d/.test(next)) continue;
      return i;
    }
  }
  return -1;
}

function findClosingBlockDollar(input: string, start: number): number {
  for (let i = start; i < input.length - 1; i += 1) {
    if (input[i] === "\\" && i + 1 < input.length) {
      i += 1;
      continue;
    }
    if (input[i] === "$" && input[i + 1] === "$") {
      return i;
    }
  }
  return -1;
}

function parseMathSegments(input: string): MathSegment[] {
  const segments: MathSegment[] = [];
  let textBuf = "";
  let i = 0;

  const flushText = () => {
    if (textBuf.length > 0) {
      segments.push({ kind: "text", value: textBuf });
      textBuf = "";
    }
  };

  while (i < input.length) {
    const ch = input[i];
    const next = input[i + 1];

    if (ch === "\\" && next === "$") {
      textBuf += "$";
      i += 2;
      continue;
    }

    if (ch === "$" && next === "$") {
      const closeIdx = findClosingBlockDollar(input, i + 2);
      if (closeIdx > i + 2) {
        flushText();
        segments.push({
          kind: "block",
          value: input.slice(i + 2, closeIdx).trim(),
        });
        i = closeIdx + 2;
        continue;
      }
      textBuf += "$$";
      i += 2;
      continue;
    }

    if (ch === "$" && next !== undefined && !/\s/.test(next) && next !== "$") {
      const closeIdx = findClosingInlineDollar(input, i + 1);
      if (closeIdx > i + 1) {
        flushText();
        segments.push({
          kind: "inline",
          value: input.slice(i + 1, closeIdx).trim(),
        });
        i = closeIdx + 1;
        continue;
      }
    }

    textBuf += ch;
    i += 1;
  }

  flushText();
  return segments;
}

function MathFormula({
  latex,
  displayMode,
}: {
  latex: string;
  displayMode: boolean;
}) {
  const ref = useRef<HTMLSpanElement | null>(null);

  useLayoutEffect(() => {
    const node = ref.current;
    if (!node) return;
    katex.render(latex, node, {
      ...KATEX_BASE_OPTIONS,
      displayMode,
    });
  }, [latex, displayMode]);

  return (
    <span
      ref={ref}
      className={displayMode ? "math-block-inner" : "math-inline"}
    />
  );
}

function renderProseWithBreaks(text: string, keyPrefix: string): ReactNode[] {
  const lines = text.split("\n");
  return lines.map((line, index) => (
    <Fragment key={`${keyPrefix}-l${index}`}>
      {index > 0 && <br />}
      {line}
    </Fragment>
  ));
}

interface MathTextProps {
  text: string;
  inline?: boolean;
  className?: string;
}

/**
 * Renderiza texto com suporte seguro a fórmulas KaTeX inline ($...$) e em bloco ($$...$$).
 * Texto comum permanece como nó React escapado; apenas trechos matemáticos passam pelo KaTeX
 * via katex.render com trust: false e throwOnError: false (sem dangerouslySetInnerHTML).
 */
export function MathText({ text, inline = false, className }: MathTextProps) {
  const segments = useMemo(() => parseMathSegments(text), [text]);

  if (inline) {
    return (
      <span className={className}>
        {segments.map((segment, index) => {
          if (segment.kind === "text") {
            return <Fragment key={`t-${index}`}>{segment.value}</Fragment>;
          }
          if (segment.kind === "block") {
            return (
              <span key={`b-${index}`} className="math-block-inline">
                <MathFormula latex={segment.value} displayMode />
              </span>
            );
          }
          return (
            <MathFormula
              key={`m-${index}`}
              latex={segment.value}
              displayMode={false}
            />
          );
        })}
      </span>
    );
  }

  // Agrupa texto e fórmulas inline em parágrafos (<p>) separados por linhas em branco
  // ou por blocos matemáticos ($$...$$), garantindo HTML válido e boa leitura editorial.
  const blocks: Array<
    | { kind: "paragraph"; nodes: ReactNode[] }
    | { kind: "math"; value: string }
  > = [];
  let currentParagraph: ReactNode[] = [];

  const flushParagraph = () => {
    if (currentParagraph.length > 0) {
      blocks.push({ kind: "paragraph", nodes: currentParagraph });
      currentParagraph = [];
    }
  };

  segments.forEach((segment, segIndex) => {
    if (segment.kind === "block") {
      flushParagraph();
      blocks.push({ kind: "math", value: segment.value });
      return;
    }

    if (segment.kind === "inline") {
      currentParagraph.push(
        <MathFormula
          key={`mi-${segIndex}`}
          latex={segment.value}
          displayMode={false}
        />
      );
      return;
    }

    const parts = segment.value.split(/\n{2,}/);
    parts.forEach((part, partIndex) => {
      if (partIndex > 0) {
        flushParagraph();
      }
      const trimmed =
        partIndex === 0 && currentParagraph.length === 0
          ? part.replace(/^\n+/, "")
          : part;
      const cleaned =
        partIndex === parts.length - 1 ? trimmed : trimmed.replace(/\n+$/, "");
      if (cleaned.length > 0) {
        currentParagraph.push(
          ...renderProseWithBreaks(cleaned, `p-${segIndex}-${partIndex}`)
        );
      }
    });
  });

  flushParagraph();

  return (
    <div className={className ? `math-text ${className}` : "math-text"}>
      {blocks.map((block, index) => {
        if (block.kind === "math") {
          return (
            <div key={`mb-${index}`} className="math-block">
              <MathFormula latex={block.value} displayMode />
            </div>
          );
        }
        return <p key={`mp-${index}`}>{block.nodes}</p>;
      })}
    </div>
  );
}
