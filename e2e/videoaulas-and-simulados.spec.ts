import { expect, test } from "@playwright/test";

const MOCK_VIDEOS = [
  {
    _id: "vid-alg-01",
    title: "Equações, produtos notáveis e manipulação algébrica",
    description: "Módulo gratuito do Portal da OBMEP com videoaulas e apostilas.",
    url: "https://portaldaobmep.impa.br/",
    platform: "portal-obmep",
    author: "Portal da OBMEP — IMPA",
    authorUrl: "https://portaldaobmep.impa.br/",
    area: "matematica",
    topic: "algebra",
    olympiads: ["obmep", "mandacaru"],
    difficulty: "facil",
    format: "curso",
    durationMinutes: 180,
    language: "pt-BR",
    published: true,
  },
  {
    _id: "vid-geo-02",
    title: "Triângulos, ângulos e áreas na Geometria Plana",
    description: "Aula curta com resoluções de problemas do canal oficial da OBMEP.",
    url: "https://www.youtube.com/@OBMEPOficial",
    platform: "youtube",
    author: "Canal Oficial OBMEP",
    authorUrl: "https://www.youtube.com/@OBMEPOficial",
    area: "matematica",
    topic: "geometria",
    olympiads: ["obmep", "canguru"],
    difficulty: "facil",
    format: "aula",
    durationMinutes: 14,
    language: "pt-BR",
    published: true,
  },
];

const MOCK_SIMULADO_QUESTIONS = [
  {
    _id: "507f1f77bcf86cd799439101",
    title: "Soma de quadrados",
    statement: "Se $x + y = 7$ e $xy = 10$, qual é o valor de $$x^2 + y^2$$?",
    olympiad: "obmep",
    level: "Nível 2",
    topic: "algebra",
    difficulty: "facil",
    type: "multipla_escolha",
    options: [
      { label: "A", text: "$19$" },
      { label: "B", text: "$29$" },
      { label: "C", text: "$39$" },
    ],
    isOriginal: true,
    sourceNote: "Questão autoral PreparOlímpia.",
  },
  {
    _id: "507f1f77bcf86cd799439102",
    title: "Área do triângulo retângulo",
    statement: "Um triângulo retângulo tem catetos $6$ e $8$. Qual é sua área?",
    olympiad: "canguru",
    level: "Nível 1",
    topic: "geometria",
    difficulty: "medio",
    type: "multipla_escolha",
    options: [
      { label: "A", text: "$14$" },
      { label: "B", text: "$24$" },
      { label: "C", text: "$48$" },
    ],
    isOriginal: true,
    sourceNote: "Questão autoral PreparOlímpia.",
  },
];

const MOCK_SIMULADO_ANSWER_KEYS: Record<
  string,
  { correctOption: string; hint: string; authorSolution: string }
> = {
  "507f1f77bcf86cd799439101": {
    correctOption: "B",
    hint: "Use o quadrado da soma.",
    authorSolution: "Temos $x^2 + y^2 = (x+y)^2 - 2xy = 49 - 20 = 29$.",
  },
  "507f1f77bcf86cd799439102": {
    correctOption: "B",
    hint: "Metade do produto dos catetos.",
    authorSolution: "Calculamos $A = \\frac{6 \\cdot 8}{2} = 24$.",
  },
};

test.describe("Etapa 5 — Videoaulas e Simulados", () => {
  test.beforeEach(async ({ page }) => {
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 401,
        contentType: "application/json",
        body: JSON.stringify({ error: "Sessão ausente." }),
      });
    });

    await page.route("**/api/videos**", async (route) => {
      const url = new URL(route.request().url());
      const topic = url.searchParams.get("topic") || "";
      const platform = url.searchParams.get("platform") || "";
      const format = url.searchParams.get("format") || "";
      const duration = url.searchParams.get("duration") || "";

      const filtered = MOCK_VIDEOS.filter((v) => {
        if (topic && v.topic !== topic) return false;
        if (platform && v.platform !== platform) return false;
        if (format && v.format !== format) return false;
        if (duration === "curta" && v.durationMinutes > 15) return false;
        if (duration === "media" && (v.durationMinutes <= 15 || v.durationMinutes > 45))
          return false;
        if (duration === "longa" && v.durationMinutes <= 45) return false;
        return true;
      });

      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          items: filtered,
          total: filtered.length,
          page: 1,
          limit: 60,
          totalPages: 1,
          filters: {
            topics: ["algebra", "geometria"],
            platforms: ["portal-obmep", "youtube"],
            formats: ["aula", "curso"],
            difficulties: ["facil"],
            areas: ["matematica"],
            olympiads: ["obmep", "canguru", "mandacaru"],
          },
        }),
      });
    });

    await page.route("**/api/simulados/questions**", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          items: MOCK_SIMULADO_QUESTIONS,
          totalAvailable: MOCK_SIMULADO_QUESTIONS.length,
          requested: 5,
        }),
      });
    });

    await page.route("**/api/simulados/grade", async (route) => {
      const payload = route.request().postDataJSON() as {
        title: string;
        olympiad: string;
        difficulty?: string;
        questionIds: string[];
        answers: Array<{ questionId: string; selectedOption: string }>;
        timerEnabled?: boolean;
        timeLimitSeconds?: number | null;
        elapsedSeconds?: number;
      };
      const answerMap = new Map(
        (payload.answers || []).map((a) => [a.questionId, a.selectedOption.toUpperCase()])
      );
      const answers = MOCK_SIMULADO_QUESTIONS.map((q) => {
        const chosen = answerMap.get(q._id) || "";
        const expected = MOCK_SIMULADO_ANSWER_KEYS[q._id].correctOption;
        return {
          questionId: q._id,
          selectedOption: chosen,
          correct: chosen === expected,
          topic: q.topic,
          difficulty: q.difficulty,
        };
      });
      const correctCount = answers.filter((a) => a.correct).length;
      const totalQuestions = answers.length;
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          attempt: {
            _id: "local-mock-grade-1",
            title: payload.title,
            olympiad: payload.olympiad,
            difficulty: payload.difficulty || "todas",
            questionIds: payload.questionIds,
            answers,
            totalQuestions,
            correctCount,
            accuracyPercent: Math.round((correctCount / totalQuestions) * 100),
            timerEnabled: Boolean(payload.timerEnabled),
            timeLimitSeconds: payload.timeLimitSeconds ?? null,
            elapsedSeconds: payload.elapsedSeconds ?? 0,
            byTopic: [
              { topic: "algebra", total: 1, correct: answers[0].correct ? 1 : 0, accuracyPercent: answers[0].correct ? 100 : 0 },
              { topic: "geometria", total: 1, correct: answers[1].correct ? 1 : 0, accuracyPercent: answers[1].correct ? 100 : 0 },
            ],
            byDifficulty: [
              { difficulty: "facil", total: 1, correct: answers[0].correct ? 1 : 0, accuracyPercent: answers[0].correct ? 100 : 0 },
              { difficulty: "medio", total: 1, correct: answers[1].correct ? 1 : 0, accuracyPercent: answers[1].correct ? 100 : 0 },
            ],
            completedAt: new Date().toISOString(),
          },
          review: MOCK_SIMULADO_QUESTIONS.map((q) => ({
            questionId: q._id,
            ...MOCK_SIMULADO_ANSWER_KEYS[q._id],
          })),
        }),
      });
    });

    await page.route("**/api/exam-questions**", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          items: [],
          total: 0,
          filters: { olympiads: [], years: [], levels: [], phases: [], topics: [], difficulties: [] },
        }),
      });
    });
  });

  test("Videoaulas: filtra, marca assistida/salva e não tem overflow", async ({ page }) => {
    await page.goto("/atividades/videoaulas");
    await expect(
      page.getByRole("heading", { name: "Videoaulas e Cursos Gratuitos" })
    ).toBeVisible();

    await expect(
      page.getByText("Equações, produtos notáveis e manipulação algébrica")
    ).toBeVisible();
    await expect(page.getByText("Portal da OBMEP — IMPA")).toBeVisible();

    // Marca primeira aula como assistida e salva
    const firstRow = page.locator('[data-video-id="vid-alg-01"]');
    await firstRow.getByRole("button", { name: "Marcar assistida" }).click();
    await firstRow.getByRole("button", { name: "Salvar" }).click();

    await expect(page.getByTestId("videos-watched-count")).toHaveText("1");
    await expect(page.getByTestId("videos-saved-count")).toHaveText("1");

    // Filtra por duração curta
    await page.selectOption("#video-filter-duration", "curta");
    await expect(
      page.getByText("Triângulos, ângulos e áreas na Geometria Plana")
    ).toBeVisible();
    await expect(
      page.getByText("Equações, produtos notáveis e manipulação algébrica")
    ).toHaveCount(0);

    // Sem overflow horizontal
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);
  });

  test("Hub de conteúdo exibe guia, atalhos e videoaulas recomendadas", async ({
    page,
  }) => {
    await page.goto("/atividades/matematica/conteudos/algebra");
    await expect(page.getByRole("heading", { name: "Resumo rápido do tema" })).toBeVisible();
    await expect(
      page.getByRole("link", { name: /Questões autorais de Álgebra/i })
    ).toBeVisible();
    await expect(
      page.getByRole("link", { name: /Montar simulado/i })
    ).toBeVisible();
    await expect(
      page.getByText("Equações, produtos notáveis e manipulação algébrica")
    ).toBeVisible();
  });

  test("Simulados: inicia, responde, pausa/retoma, finaliza e revisa com KaTeX", async ({
    page,
  }) => {
    await page.goto("/atividades/simulados");
    await expect(
      page.getByRole("heading", { name: "Simulados Cronometrados" })
    ).toBeVisible();

    await page.getByRole("button", { name: "Iniciar simulado" }).click();
    await expect(page.getByTestId("simulado-timer")).toBeVisible();

    // Pausa e retoma
    await page.getByRole("button", { name: "Pausar" }).click();
    await expect(page.getByText("Simulado pausado")).toBeVisible();
    await page.getByRole("button", { name: "Retomar simulado" }).click();

    // Responde questão 1 corretamente (B)
    await page.locator('label.question-option-item:has(input[value="B"])').click();
    await page.getByRole("button", { name: "Próxima" }).click();

    // Responde questão 2 incorretamente (A)
    await page.locator('label.question-option-item:has(input[value="A"])').click();
    await page.getByRole("button", { name: "Finalizar simulado" }).click();
    await page.getByRole("button", { name: "Confirmar envio" }).click();

    // Confere resumo e revisão comentada com KaTeX
    await expect(page.getByTestId("simulado-result-score")).toHaveText("1/2");
    await expect(page.getByTestId("simulado-result-accuracy")).toHaveText("50%");
    await expect(
      page.getByRole("heading", { name: "Desempenho por tema" })
    ).toBeVisible();
    await expect(
      page.getByRole("heading", { name: "Desempenho por dificuldade" })
    ).toBeVisible();
    await expect(page.locator(".katex").first()).toBeVisible();
    await expect(page.getByText("Solução comentada").first()).toBeVisible();

    // Sem overflow horizontal
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);
  });

  test("Simulados: respeita filtro ?olympiad= para enem, vestibulares, concursos, cactus, omif e oba", async ({
    page,
  }) => {
    for (const mode of ["enem", "vestibulares", "concursos", "cactus", "omif", "oba"]) {
      await page.goto(`/atividades/simulados?olympiad=${mode}`);
      await expect(page.locator("#simulado-olympiad")).toHaveValue(mode);
    }
  });

  test("Responsividade em 360px para /atividades/videoaulas e /atividades/simulados", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 360, height: 740 });
    for (const route of ["/atividades/videoaulas", "/atividades/simulados"]) {
      await page.goto(route);
      await page.waitForLoadState("networkidle");
      const overflow = await page.evaluate(
        () => document.documentElement.scrollWidth > window.innerWidth + 1
      );
      expect(overflow, `Overflow horizontal em 360px na rota ${route}`).toBe(false);
    }
  });
});
