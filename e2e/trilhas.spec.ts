import { expect, test } from "@playwright/test";

test.describe("Etapa 6 — Trilhas de Estudo Anuais, Metas, Streaks e Selos", () => {
  test.beforeEach(async ({ page }) => {
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 401,
        contentType: "application/json",
        body: JSON.stringify({ error: "Sessão ausente." }),
      });
    });
  });

  test("Hub de Trilhas exibe subcategorias ativas sem 'Em breve'", async ({
    page,
  }) => {
    await page.goto("/trilhas");
    await expect(
      page.getByRole("heading", { name: "Trilhas de Estudo" })
    ).toBeVisible();
    const main = page.locator("main");
    await expect(main.getByRole("link", { name: /Todas as trilhas/i })).toBeVisible();
    await expect(main.getByRole("link", { name: /Minhas trilhas/i })).toBeVisible();
    await expect(main.getByRole("link", { name: /Metas e selos/i })).toBeVisible();
    await expect(page.locator("main .coming-soon-badge")).toHaveCount(0);

    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);
  });

  test("Fluxo completo: iniciar trilha, concluir etapa, pausar/retomar, Minhas Trilhas e Metas/Selos", async ({
    page,
  }) => {
    // 1. Todas as Trilhas
    await page.goto("/trilhas/todas");
    await expect(
      page.getByRole("heading", { name: "Todas as Trilhas" })
    ).toBeVisible();

    const obmepCard = page.locator('[data-track-id="obmep-anual"]');
    await expect(obmepCard).toBeVisible();
    await obmepCard.getByRole("link", { name: /Abrir trilha|Continuar trilha/i }).click();
    await expect(page).toHaveURL(/\/trilhas\/curso\/obmep-anual$/);

    const courseRoot = page.locator('[data-track-id="obmep-anual"]');
    await courseRoot.getByRole("button", { name: "Iniciar trilha" }).click();
    await expect(courseRoot).toHaveAttribute("data-track-status", "active");

    // Conclui primeira etapa da OBMEP dentro da página do curso
    const firstStep = courseRoot.locator('[data-step-id="obmep-m1-e1"]');
    await firstStep.locator("button.trilha-step-check").click();
    await expect(firstStep).toHaveClass(/is-checked/);

    // Pausa e retoma a trilha
    await courseRoot.getByRole("button", { name: "Pausar trilha" }).click();
    await expect(courseRoot).toHaveAttribute("data-track-status", "paused");
    await courseRoot.getByRole("button", { name: "Retomar trilha" }).click();
    await expect(courseRoot).toHaveAttribute("data-track-status", "active");

    // Volta para Todas as Trilhas e testa filtro por área Astronomia
    await page.goto("/trilhas/todas");
    await expect(page.getByTestId("tracks-started-count")).toHaveText("1");
    await page.selectOption("#track-filter-area", "astronomia");
    await expect(page.locator('[data-track-id="oba-anual"]')).toBeVisible();
    await expect(page.locator('[data-track-id="obafog-anual"]')).toBeVisible();
    await expect(page.locator('[data-track-id="obmep-anual"]')).toHaveCount(0);

    // 2. Minhas Trilhas (percentual, retomada rápida e revisão de pontos fracos)
    await page.goto("/trilhas/minhas");
    await expect(
      page.getByRole("heading", { name: "Minhas Trilhas" })
    ).toBeVisible();
    await expect(
      page.getByRole("heading", { name: "OBMEP — Plano Anual" })
    ).toBeVisible();
    await expect(page.getByText("Retomada rápida")).toBeVisible();
    await expect(
      page.getByRole("heading", { name: "Revisão de pontos fracos" })
    ).toBeVisible();

    // 3. Metas e Selos (streak America/Sao_Paulo, metas configuráveis e selos desbloqueados)
    await page.goto("/trilhas/metas");
    await expect(
      page.getByRole("heading", { name: "Metas e Selos" })
    ).toBeVisible();
    await expect(page.getByTestId("current-streak-value")).toHaveText("1");
    await expect(page.getByText("America/Sao_Paulo").first()).toBeVisible();
    await expect(
      page.locator('[data-badge-id="primeira-trilha"]')
    ).toHaveAttribute("data-unlocked", "true");

    // Ajusta metas semanais (abre o editor sob demanda)
    await page.getByRole("button", { name: "Ajustar metas" }).click();
    await page.fill("#goal-questions", "15");
    await page.fill("#goal-videos", "4");
    await page.fill("#goal-modules", "2");
    await page.getByRole("button", { name: "Salvar metas semanais" }).click();
    await expect(
      page.getByText("Metas semanais salvas neste navegador.")
    ).toBeVisible();
    await expect(page.getByText("0/15")).toBeVisible();

    // Confere persistência após reload
    await page.reload();
    await expect(page.getByText("0/15")).toBeVisible();
  });

  test("Usuário autenticado sincroniza simulados do backend em Metas/Selos e Minhas Trilhas", async ({
    page,
  }) => {
    const todayIso = new Date().toISOString();
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          user: {
            id: "660000000000000000000009",
            name: "Estudante Olímpico",
            email: "olimpico@exemplo.com",
            role: "student",
            completedChecklistKeys: [],
            questionProgress: [],
            videoProgress: [],
            trackProgress: [],
            studyActivityDates: [],
          },
        }),
      });
    });

    await page.route("**/api/simulados/attempts", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          items: [
            {
              _id: "remote-attempt-1",
              title: "Simulado OBA (2 questões)",
              olympiad: "oba",
              difficulty: "todas",
              questionIds: ["q1", "q2"],
              answers: [],
              totalQuestions: 2,
              correctCount: 1,
              accuracyPercent: 50,
              timerEnabled: false,
              timeLimitSeconds: null,
              elapsedSeconds: 95,
              byTopic: [
                { topic: "geometria", total: 2, correct: 1, accuracyPercent: 50 },
              ],
              byDifficulty: [
                { difficulty: "medio", total: 2, correct: 1, accuracyPercent: 50 },
              ],
              completedAt: todayIso,
            },
          ],
        }),
      });
    });

    await page.goto("/trilhas/metas");
    await expect(
      page.locator('[data-badge-id="primeiro-simulado"]')
    ).toHaveAttribute("data-unlocked", "true");
    await expect(page.getByTestId("current-streak-value")).toHaveText("1");

    await page.goto("/trilhas/minhas");
    await expect(
      page.getByText(/1\/2 acertos \(50%\) nos simulados registrados/i)
    ).toBeVisible();
  });

  test("Responsividade sem overflow horizontal em 360px em todas as rotas de Trilhas", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 360, height: 740 });
    for (const route of [
      "/trilhas",
      "/trilhas/todas",
      "/trilhas/curso/obmep-anual",
      "/trilhas/minhas",
      "/trilhas/metas",
    ]) {
      await page.goto(route);
      await page.waitForLoadState("networkidle");
      const overflow = await page.evaluate(
        () => document.documentElement.scrollWidth > window.innerWidth + 1
      );
      expect(overflow, `Overflow horizontal em 360px na rota ${route}`).toBe(
        false
      );
    }
  });
});
