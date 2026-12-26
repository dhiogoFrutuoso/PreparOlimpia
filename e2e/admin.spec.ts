import { expect, test } from "@playwright/test";

const MOCK_ADMIN = {
  id: "660000000000000000000099",
  name: "Admin PreparOlímpia",
  nickname: "admin",
  email: "admin@exemplo.com",
  role: "admin" as const,
  emailVerified: true,
  createdAt: "2026-01-10T12:00:00.000Z",
  completedChecklistKeys: [],
  questionProgress: [],
};

const MOCK_STUDENT = {
  ...MOCK_ADMIN,
  id: "660000000000000000000002",
  name: "Lucas Estudante",
  email: "lucas@exemplo.com",
  role: "student" as const,
};

const MOCK_FIGURE_QUESTION = {
  _id: "q-fig-01",
  title: "Losango inscrito pelos pontos médios",
  statement:
    "No retângulo $ABCD$, temos $AB = 8\\text{ cm}$ e $BC = 6\\text{ cm}$. Qual é a área de $MNPQ$?",
  olympiad: "canguru",
  level: "Nível 1",
  topic: "geometria",
  difficulty: "facil",
  type: "multipla_escolha",
  options: [
    { label: "A", text: "$18\\text{ cm}^2$" },
    { label: "B", text: "$24\\text{ cm}^2$" },
    { label: "C", text: "$36\\text{ cm}^2$" },
  ],
  correctOption: "B",
  hint: "As diagonais do losango coincidem com os lados do retângulo.",
  authorSolution: "A área é $A = \\frac{6 \\cdot 8}{2} = 24\\text{ cm}^2$.",
  figure: {
    url: "/figures/losango-pontos-medios.svg",
    alt: "Retângulo ABCD de lados AB igual a 8 cm e BC igual a 6 cm com losango MNPQ sombreado.",
    caption: "Figura 1 — Retângulo ABCD e quadrilátero MNPQ.",
  },
  isOriginal: true,
  sourceNote: "Questão autoral PreparOlímpia.",
  published: true,
  deletedAt: null,
};

test.describe("Etapa 3 — Painel Administrativo, Figuras e Reporte de Erro", () => {
  test("/admin bloqueia visitante e estudante", async ({ page }) => {
    // Visitante (401)
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 401,
        contentType: "application/json",
        body: JSON.stringify({ error: "Sessão ausente." }),
      });
    });

    await page.goto("/admin", { waitUntil: "networkidle" });
    await expect(page.getByRole("heading", { name: "Acesso restrito" })).toBeVisible();
    await expect(page.getByRole("link", { name: /Ir para login/i })).toBeVisible();

    // Estudante (role: "student")
    await page.unroute("**/api/auth/me");
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ user: MOCK_STUDENT }),
      });
    });

    await page.goto("/admin", { waitUntil: "networkidle" });
    await expect(
      page.getByRole("heading", { name: "Permissão insuficiente" })
    ).toBeVisible();
  });

  test("/admin renderiza abas de questões, provas/tags e mensagens sem overflow em 360px, 390px e 1440px", async ({
    page,
  }) => {
    const errors: string[] = [];
    page.on("pageerror", (err) => errors.push(err.message));

    let contactStatus = "new";

    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ user: MOCK_ADMIN }),
      });
    });

    await page.route("**/api/admin/overview", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          questions: { published: 10, draft: 1, deleted: 0 },
          pastExams: 42,
          examTags: 85,
          contacts: { new: contactStatus === "new" ? 1 : 0, inReview: 0, resolved: 0 },
          cloudinaryConfigured: false,
        }),
      });
    });

    await page.route("**/api/admin/questions**", async (route) => {
      if (route.request().method() === "GET") {
        await route.fulfill({
          status: 200,
          contentType: "application/json",
          body: JSON.stringify({
            items: [MOCK_FIGURE_QUESTION],
            total: 1,
            page: 1,
            limit: 50,
            totalPages: 1,
          }),
        });
        return;
      }
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ ...MOCK_FIGURE_QUESTION, published: false }),
      });
    });

    await page.route("**/api/admin/past-exams**", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          items: [
            {
              _id: "ex-1",
              olympiad: "obmep",
              year: 2024,
              phase: "1ª Fase",
              level: "Nível 2",
              examPdfUrl: "https://www.obmep.org.br/provas.htm",
              officialPortalUrl: "https://www.obmep.org.br/provas.htm",
              published: true,
            },
          ],
          total: 1,
        }),
      });
    });

    await page.route("**/api/admin/exam-questions**", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          items: [
            {
              _id: "tag-1",
              area: "matematica",
              olympiad: "obmep",
              year: 2024,
              phase: "1ª Fase",
              level: "Nível 2",
              questionNumber: 3,
              title: "Contagem de caminhos em grade",
              topic: "combinatoria",
              subtopics: ["contagem"],
              difficulty: "medio",
              examPdfUrl: "https://www.obmep.org.br/provas.htm",
              published: true,
            },
          ],
          total: 1,
        }),
      });
    });

    await page.route("**/api/admin/contact**", async (route) => {
      if (route.request().method() === "PATCH") {
        const body = route.request().postDataJSON() as { status?: string };
        if (body.status) contactStatus = body.status;
        await route.fulfill({
          status: 200,
          contentType: "application/json",
          body: JSON.stringify({
            _id: "msg-1",
            name: "Ana Costa",
            email: "ana@exemplo.com",
            subject: "erro-questao",
            message: "Referência: Questão teste. Gabarito merece revisão.",
            consentLgpd: true,
            status: contactStatus,
            createdAt: "2026-12-26T12:00:00.000Z",
          }),
        });
        return;
      }
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          items: [
            {
              _id: "msg-1",
              name: "Ana Costa",
              email: "ana@exemplo.com",
              subject: "erro-questao",
              message: "Referência: Questão teste. Gabarito merece revisão.",
              consentLgpd: true,
              status: contactStatus,
              createdAt: "2026-12-26T12:00:00.000Z",
            },
          ],
          total: 1,
        }),
      });
    });

    for (const vp of [
      { width: 360, height: 780 },
      { width: 390, height: 844 },
      { width: 1440, height: 900 },
    ]) {
      await page.setViewportSize(vp);
      await page.goto("/admin", { waitUntil: "networkidle" });
      await expect(
        page.getByRole("heading", { name: "Painel Administrativo" })
      ).toBeVisible();
      await expect(page.getByText(MOCK_FIGURE_QUESTION.title)).toBeVisible();

      const overflow = await page.evaluate(
        () => document.documentElement.scrollWidth > window.innerWidth + 1
      );
      expect(overflow, `Overflow em /admin aba questões (${vp.width}px)`).toBe(false);
    }

    // Abre editor com pré-visualização KaTeX e figura
    await page.getByRole("button", { name: /Editar/i }).first().click();
    await expect(page.getByLabel("Pré-visualização ao vivo")).toBeVisible();
    await expect(
      page.locator(".admin-preview-pane .question-figure img")
    ).toBeVisible();
    await page.getByRole("button", { name: "Fechar editor" }).click();

    // Aba Provas e tags
    await page.getByRole("tab", { name: /Provas e tags/i }).click();
    await expect(page.getByText(/OBMEP 2024/i)).toBeVisible();
    await page.getByRole("tab", { name: /Tags \(ExamQuestionTag\)/i }).click();
    await expect(page.getByText(/Contagem de caminhos em grade/i)).toBeVisible();

    // Aba Mensagens + atualização de status
    await page.getByRole("tab", { name: /Mensagens/i }).click();
    await expect(
      page.getByRole("heading", { name: /Ana Costa/i })
    ).toBeVisible();
    await page.locator("#status-msg-1").selectOption("in_review");
    await expect(
      page.getByText(/Status da mensagem atualizado/i)
    ).toBeVisible();

    const overflowAfter = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflowAfter, "Overflow em /admin aba mensagens").toBe(false);
    expect(errors).toEqual([]);
  });

  test("figuras responsivas com alt e botão de reporte nas questões e provas", async ({
    page,
  }) => {
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 401,
        contentType: "application/json",
        body: JSON.stringify({ error: "Sessão ausente." }),
      });
    });

    await page.route("**/api/questions**", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          items: [MOCK_FIGURE_QUESTION],
          total: 1,
          page: 1,
          limit: 10,
          totalPages: 1,
          filters: {
            olympiads: ["canguru"],
            topics: ["geometria"],
            levels: ["Nível 1"],
            difficulties: ["facil"],
          },
        }),
      });
    });

    await page.route("**/api/olympiads/obmep/exams**", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          olympiad: "obmep",
          items: [
            {
              _id: "ex-obmep-1",
              olympiad: "obmep",
              year: 2024,
              phase: "1ª Fase",
              level: "Nível 2",
              examPdfUrl: "https://www.obmep.org.br/provas.htm",
              officialPortalUrl: "https://www.obmep.org.br/provas.htm",
            },
          ],
          total: 1,
          filters: { years: [2024], levels: ["Nível 2"], phases: ["1ª Fase"] },
        }),
      });
    });

    // Checa figura responsiva e alt em 360px
    await page.setViewportSize({ width: 360, height: 780 });
    await page.goto("/atividades/matematica/mistos", { waitUntil: "networkidle" });
    const img = page.locator(".question-figure img").first();
    await expect(img).toBeVisible();
    const altText = await img.getAttribute("alt");
    expect(altText && altText.length >= 10).toBe(true);

    const overflowQ = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflowQ, "Overflow com figura em 360px").toBe(false);

    // Reporte de erro a partir da questão -> pré-preenche /contato
    await page.getByRole("link", { name: /Relatar erro/i }).first().click();
    await expect(page).toHaveURL(/\/contato\?subject=erro-questao/);
    await expect(page.locator("#assunto")).toHaveValue("erro-questao");
    await expect(page.locator("#mensagem")).toHaveValue(/Losango inscrito/);

    // Reporte de link quebrado a partir da página de provas
    await page.goto("/olimpiadas/obmep/provas", { waitUntil: "networkidle" });
    const overflowExams = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflowExams, "Overflow em provas com botão Reportar").toBe(false);

    await page.getByRole("link", { name: /Reportar/i }).first().click();
    await expect(page).toHaveURL(/\/contato\?subject=link-quebrado/);
    await expect(page.locator("#assunto")).toHaveValue("link-quebrado");
    await expect(page.locator("#mensagem")).toHaveValue(/OBMEP 2024/);
  });
});
