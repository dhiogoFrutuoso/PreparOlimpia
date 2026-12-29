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

test.describe("Organização Oficiais vs Autorais, Player YouTube, Exposição de Dados e Aba Admin", () => {
  test("Matemática separa Questões Oficiais e Questões Autorais com subcategorias claras e dados expostos", async ({
    page,
  }) => {
    await page.goto("/atividades/matematica", { waitUntil: "networkidle" });
    await expect(
      page.locator('main a[href="/atividades/matematica/oficiais"]')
    ).toBeVisible();
    await expect(
      page.locator('main a[href="/atividades/matematica/autorais"]')
    ).toBeVisible();

    // Fluxo Questões Oficiais -> Conteúdos específicos oficiais e Mistos oficiais
    await page.locator('main a[href="/atividades/matematica/oficiais"]').click();
    await expect(page).toHaveURL(/\/atividades\/matematica\/oficiais$/);
    await expect(page.getByText(/Acervo oficial/i).first()).toBeVisible();
    await expect(
      page.locator("main").getByRole("link", { name: /Conteúdos específicos oficiais/i })
    ).toBeVisible();
    await expect(
      page.locator("main").getByRole("link", { name: /Mistos oficiais/i })
    ).toBeVisible();

    // Abre Mistos oficiais e confirma que o catálogo real aparece sem precisar de mocks
    await page.locator("main").getByRole("link", { name: /Mistos oficiais/i }).click();
    await expect(page).toHaveURL(/\/atividades\/matematica\/oficiais\/mistos$/);
    await expect(page.locator(".mapped-question-row").first()).toBeVisible();

    // Fluxo Questões Autorais -> Por conteúdos e Inspiradas nas olimpíadas
    await page.goto("/atividades/matematica/autorais", { waitUntil: "networkidle" });
    await expect(page.getByText(/separado das provas oficiais/i)).toBeVisible();
    await expect(
      page.locator("main").getByRole("link", { name: /Questões autorais por conteúdos/i })
    ).toBeVisible();
    await expect(
      page.locator("main").getByRole("link", { name: /Inspiradas nas olimpíadas/i })
    ).toBeVisible();

    // Abre lista autoral e confirma questões autorais carregadas diretamente do catálogo
    await page
      .locator("main")
      .getByRole("link", { name: /Questões autorais por conteúdos/i })
      .click();
    await expect(page).toHaveURL(/\/atividades\/matematica\/mistos$/);
    await expect(page.locator("article.question-card-editorial").first()).toBeVisible();

    // Simulado exibe aviso claro de base exclusiva autoral e monta questões reais
    await page.goto("/atividades/simulados", { waitUntil: "networkidle" });
    await expect(page.getByText(/Exclusivo banco autoral/i)).toBeVisible();
    await page.getByRole("button", { name: "Iniciar simulado" }).click();
    await expect(page.getByTestId("simulado-timer")).toBeVisible();
  });

  test("Videoaulas possui aba Conteúdos específicos (Matemática) e player oficial do YouTube com créditos", async ({
    page,
  }) => {
    await page.goto("/atividades/videoaulas", { waitUntil: "networkidle" });
    await expect(page.locator(".video-lesson-row").first()).toBeVisible();

    // Abre aba Conteúdos específicos (Matemática)
    await page
      .getByRole("tab", { name: /Conteúdos específicos \(Matemática\)/i })
      .click();
    await expect(page).toHaveURL(/view=especificos/);

    // Todos os 6 conteúdos de Matemática visíveis
    for (const label of [
      "Álgebra",
      "Geometria",
      "Combinatória",
      "Teoria dos Números",
      "Raciocínio Lógico",
      "Probabilidade e Estatística",
    ]) {
      await expect(
        page.locator(".video-specific-group").getByRole("heading", { name: label, exact: true })
      ).toBeVisible();
    }

    // Abre o player oficial do YouTube embutido no site
    const playHereBtn = page.getByRole("button", { name: /Assistir no site/i }).first();
    await expect(playHereBtn).toBeVisible();
    await playHereBtn.click();

    const iframe = page.locator(".video-embed-box iframe").first();
    await expect(iframe).toBeVisible();
    const src = await iframe.getAttribute("src");
    expect(src).toMatch(/^https:\/\/www\.youtube-nocookie\.com\/embed\//);
    await expect(page.locator(".video-embed-credit").first()).toContainText("Crédito:");

    // Zero overflow em 360px com player aberto
    await page.setViewportSize({ width: 360, height: 780 });
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);
  });

  test("Aba Admin na navbar aparece apenas para admin (oculta para visitante e estudante)", async ({
    page,
    isMobile,
  }) => {
    // 1. Visitante
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 401,
        contentType: "application/json",
        body: JSON.stringify({ error: "Sessão ausente." }),
      });
    });
    await page.goto("/", { waitUntil: "networkidle" });
    await expect(page.locator("header").getByRole("link", { name: /Admin/i })).toHaveCount(0);

    // 2. Estudante
    await page.unroute("**/api/auth/me");
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ user: MOCK_STUDENT }),
      });
    });
    await page.goto("/", { waitUntil: "networkidle" });
    await expect(page.locator("header").getByRole("link", { name: /Admin/i })).toHaveCount(0);

    // 3. Admin
    await page.unroute("**/api/auth/me");
    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ user: MOCK_ADMIN }),
      });
    });
    await page.goto("/", { waitUntil: "networkidle" });
    const adminLink = isMobile
      ? page.locator("header .mobile-admin-pill")
      : page.locator("header .lxp-topbar-nav").getByRole("link", { name: "Admin", exact: true });
    await expect(adminLink).toBeVisible();
    await expect(adminLink).toHaveAttribute("href", "/admin");

    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);
  });
});
