import { expect, test } from "@playwright/test";

const MOCK_USER = {
  id: "660000000000000000000001",
  name: "Maria Oliveira",
  nickname: "maria_ce",
  email: "maria@exemplo.com",
  role: "student" as const,
  emailVerified: false,
  createdAt: "2026-01-15T12:00:00.000Z",
  completedChecklistKeys: ["obmep:1", "oba:2"],
  questionProgress: [
    {
      questionId: "q1",
      selectedOption: "B",
      correct: true,
      selfAssessed: false,
      answeredAt: "2026-12-20T14:00:00.000Z",
    },
    {
      questionId: "q2",
      selectedOption: "A",
      correct: false,
      selfAssessed: false,
      answeredAt: "2026-12-21T14:00:00.000Z",
    },
  ],
};

test.describe("PreparOlímpia — Perfil LGPD & Recuperação de Conta", () => {
  test("estado visitante de /perfil renderiza sem overflow em 360px, 390px e 1440px", async ({
    page,
  }) => {
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 401,
        contentType: "application/json",
        body: JSON.stringify({ error: "Sessão ausente." }),
      });
    });

    for (const vp of [
      { width: 360, height: 740 },
      { width: 390, height: 844 },
      { width: 1440, height: 900 },
    ]) {
      await page.setViewportSize(vp);
      await page.goto("/perfil", { waitUntil: "networkidle" });
      await expect(page.getByRole("heading", { name: "Meu perfil" })).toBeVisible();
      await expect(
        page.getByRole("link", { name: /Entrar ou criar conta/i })
      ).toBeVisible();
      await expect(
        page.getByText(/continua salvo localmente mesmo sem login/i)
      ).toBeVisible();

      const overflow = await page.evaluate(
        () => document.documentElement.scrollWidth > window.innerWidth + 1
      );
      expect(overflow, `Overflow em /perfil visitante (${vp.width}px)`).toBe(false);
    }
  });

  test("fluxo autenticado em /perfil: resumo, edição, exportação JSON e exclusão", async ({
    page,
  }) => {
    let currentUser = { ...MOCK_USER };
    let exportCalled = false;
    let deletedPayload: { password?: string; confirmation?: string } | null = null;

    await page.route("**/api/auth/me", async (route) => {
      const method = route.request().method();
      if (method === "GET") {
        await route.fulfill({
          status: 200,
          contentType: "application/json",
          body: JSON.stringify({ user: currentUser }),
        });
        return;
      }
      if (method === "PATCH") {
        const body = route.request().postDataJSON() as {
          name?: string;
          nickname?: string;
        };
        currentUser = {
          ...currentUser,
          ...(body.name !== undefined ? { name: body.name } : {}),
          ...(body.nickname !== undefined ? { nickname: body.nickname } : {}),
        };
        await route.fulfill({
          status: 200,
          contentType: "application/json",
          body: JSON.stringify({ user: currentUser }),
        });
        return;
      }
      if (method === "DELETE") {
        deletedPayload = route.request().postDataJSON() as {
          password?: string;
          confirmation?: string;
        };
        await route.fulfill({
          status: 200,
          contentType: "application/json",
          body: JSON.stringify({
            ok: true,
            message: "Conta excluída permanentemente.",
          }),
        });
        return;
      }
      await route.continue();
    });

    await page.route("**/api/auth/me/export", async (route) => {
      exportCalled = true;
      await route.fulfill({
        status: 200,
        headers: {
          "Content-Type": "application/json; charset=utf-8",
          "Content-Disposition": 'attachment; filename="preparolimpia-dados-2026-12-26.json"',
        },
        body: JSON.stringify({
          platform: "PreparOlímpia",
          account: {
            id: currentUser.id,
            name: currentUser.name,
            nickname: currentUser.nickname,
            email: currentUser.email,
          },
          summary: {
            totalAnswered: 2,
            correctCount: 1,
            accuracyPercent: 50,
            checklistCompletedCount: 2,
          },
        }),
      });
    });

    await page.goto("/perfil", { waitUntil: "networkidle" });
    await expect(page.getByRole("heading", { name: /Olá, maria_ce/i })).toBeVisible();
    await expect(page.getByText("50%")).toBeVisible();

    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow, "Overflow em /perfil autenticado").toBe(false);

    // Edição de nome e apelido
    await page.getByLabel("Nome").fill("Maria Clara Oliveira");
    await page.getByLabel("Apelido público (opcional)").fill("mclara_obm");
    await page.getByRole("button", { name: /Salvar alterações/i }).click();
    await expect(page.getByText(/Dados atualizados com sucesso/i)).toBeVisible();
    await expect(page.getByRole("heading", { name: /Olá, mclara_obm/i })).toBeVisible();

    // Exportação JSON
    await page.getByRole("button", { name: /Baixar meus dados \(JSON\)/i }).click();
    await expect.poll(() => exportCalled).toBe(true);
    await expect(page.getByText(/preparado para download/i)).toBeVisible();

    // Fluxo de confirmação de exclusão permanente
    await page.getByRole("button", { name: /Quero excluir minha conta/i }).click();
    await page.getByLabel(/Digite EXCLUIR para confirmar/i).fill("EXCLUIR");
    await page.getByLabel("Senha atual").fill("SenhaForte123");
    await page.getByRole("button", { name: /Confirmar exclusão permanente/i }).click();

    await expect
      .poll(() => deletedPayload)
      .toEqual({ password: "SenhaForte123", confirmation: "EXCLUIR" });
    await expect(page).toHaveURL(/\/$/);
  });

  test("rotas /esqueci-senha, /redefinir-senha e /verificar-email carregam sem erro e sem overflow", async ({
    page,
  }) => {
    const errors: string[] = [];
    page.on("pageerror", (err) => errors.push(err.message));

    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 401,
        contentType: "application/json",
        body: JSON.stringify({ error: "Sessão ausente." }),
      });
    });

    await page.route("**/api/auth/forgot-password", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({
          ok: true,
          message:
            "Se o e-mail estiver cadastrado, enviaremos instruções para redefinir a senha nos próximos minutos.",
        }),
      });
    });

    for (const route of [
      "/esqueci-senha",
      "/redefinir-senha",
      "/redefinir-senha?token=token_de_teste_com_tamanho_suficiente_1234",
      "/verificar-email",
    ]) {
      await page.goto(route, { waitUntil: "networkidle" });
      await expect(page.locator("h1").first()).toBeVisible();
      const overflow = await page.evaluate(
        () => document.documentElement.scrollWidth > window.innerWidth + 1
      );
      expect(overflow, `Overflow em ${route}`).toBe(false);
    }

    // Envio do formulário de recuperação
    await page.goto("/esqueci-senha", { waitUntil: "networkidle" });
    await page.getByLabel(/E-mail da conta/i).fill("estudante@exemplo.com");
    await page.getByRole("button", { name: /Enviar link de redefinição/i }).click();
    await expect(
      page.getByText(/Se o e-mail estiver cadastrado/i)
    ).toBeVisible();

    expect(errors).toEqual([]);
  });
});
