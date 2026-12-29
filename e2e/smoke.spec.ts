import { expect, test } from "@playwright/test";

const CORE_ROUTES = [
  "/",
  "/trilhas",
  "/olimpiadas",
  "/olimpiadas/obmep",
  "/olimpiadas/obmep/provas",
  "/olimpiadas/obm/provas",
  "/olimpiadas/oba",
  "/olimpiadas/oba/provas",
  "/olimpiadas/obafog",
  "/olimpiadas/obafog/provas",
  "/atividades",
  "/atividades/matematica",
  "/atividades/matematica/oficiais",
  "/atividades/matematica/oficiais/mistos",
  "/atividades/matematica/autorais",
  "/atividades/matematica/conteudos",
  "/atividades/matematica/conteudos/teoria-dos-numeros",
  "/atividades/astronomia",
  "/atividades/astronomia/oba",
  "/atividades/astronomia/oba/astronomia-ensino-medio",
  "/atividades/astronomia/obafog",
  "/atividades/matematica/mistos",
  "/atividades/matematica/olimpiadas",
  "/sobre",
  "/contato",
  "/privacidade",
  "/termos",
  "/entrar",
  "/perfil",
  "/esqueci-senha",
  "/redefinir-senha",
];

test.describe("PreparOlímpia — Smoke & Responsividade", () => {
  test("rotas principais carregam sem overflow horizontal e sem erros de console", async ({
    page,
  }) => {
    test.setTimeout(60_000);
    const errors: string[] = [];
    page.on("pageerror", (err) => errors.push(err.message));
    page.on("console", (msg) => {
      if (msg.type() === "error") {
        const text = msg.text();
        const url = msg.location().url || "";
        // API backend não sobe no preview estático
        if (
          !url.includes("/api/") &&
          !text.includes("/api/") &&
          !text.includes("ERR_CONNECTION_REFUSED")
        ) {
          errors.push(text);
        }
      }
    });

    for (const route of CORE_ROUTES) {
      await page.goto(route, { waitUntil: "networkidle" });
      await expect(page.locator("h1").first()).toBeVisible();

      const overflow = await page.evaluate(() => {
        return document.documentElement.scrollWidth > window.innerWidth + 1;
      });
      expect(overflow, `Overflow horizontal detectado em ${route}`).toBe(false);
    }

    expect(errors, `Erros de console encontrados: ${errors.join(" | ")}`).toEqual([]);
  });

  test("rota inexistente exibe página 404 dedicada sem overflow", async ({
    page,
  }) => {
    await page.goto("/rota-inexistente-etapa-1", { waitUntil: "networkidle" });
    await expect(page).toHaveURL(/\/rota-inexistente-etapa-1$/);
    await expect(
      page.getByRole("heading", { name: /Essa página saiu do mapa/i })
    ).toBeVisible();
    await expect(
      page.locator("main").getByRole("link", { name: /Voltar ao início/i })
    ).toBeVisible();
    await expect(page.locator("meta[name='robots']")).toHaveAttribute(
      "content",
      /noindex/i
    );
    await expect(page).toHaveTitle(/404|não encontrada/i);

    const overflow = await page.evaluate(() => {
      return document.documentElement.scrollWidth > window.innerWidth + 1;
    });
    expect(overflow, "Overflow horizontal detectado na página 404").toBe(false);
  });

  test("títulos e meta descriptions mudam dinamicamente entre rotas", async ({
    page,
  }) => {
    await page.goto("/", { waitUntil: "networkidle" });
    const homeTitle = await page.title();
    const homeDesc = await page
      .locator('meta[name="description"]')
      .getAttribute("content");
    expect(homeTitle).toContain("PreparOlímpia");
    expect(homeDesc).toMatch(/OBA/i);
    expect(homeDesc).toMatch(/OBAFOG/i);

    await page.goto("/olimpiadas/obmep", { waitUntil: "networkidle" });
    const obmepTitle = await page.title();
    const obmepDesc = await page
      .locator('meta[name="description"]')
      .getAttribute("content");
    expect(obmepTitle).toContain("OBMEP");
    expect(obmepTitle).not.toBe(homeTitle);
    expect(obmepDesc).not.toBe(homeDesc);

    await page.goto("/atividades/matematica/mistos", { waitUntil: "networkidle" });
    const questionsTitle = await page.title();
    const questionsDesc = await page
      .locator('meta[name="description"]')
      .getAttribute("content");
    expect(questionsTitle).toMatch(/Banco de Questões/i);
    expect(questionsDesc).toMatch(/KaTeX|autorais/i);

    await page.goto("/atividades/matematica/olimpiadas", {
      waitUntil: "networkidle",
    });
    await expect(
      page.locator("main").getByRole("heading", { name: "Questões por Olimpíada" })
    ).toBeVisible();
    await expect(page.locator("main").getByText(/Em breve/i)).toHaveCount(0);
  });

  test("zero overflow horizontal em 360px nas rotas críticas e 404", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 360, height: 740 });
    const checkRoutes = [
      "/",
      "/olimpiadas",
      "/atividades/matematica/olimpiadas",
      "/atividades/matematica/mistos",
      "/rota-que-nao-existe",
    ];
    for (const route of checkRoutes) {
      await page.goto(route, { waitUntil: "networkidle" });
      await expect(page.locator("h1").first()).toBeVisible();
      const overflow = await page.evaluate(() => {
        return document.documentElement.scrollWidth > window.innerWidth + 1;
      });
      expect(overflow, `Overflow em 360px na rota ${route}`).toBe(false);
    }
  });

  test("redirecionamentos de compatibilidade funcionam", async ({ page }) => {
    await page.goto("/nivel-1");
    await expect(page).toHaveURL(/\/olimpiadas\/mandacaru$/);

    await page.goto("/nivel-2");
    await expect(page).toHaveURL(/\/olimpiadas\/canguru$/);

    await page.goto("/nivel-3");
    await expect(page).toHaveURL(/\/olimpiadas$/);

    await page.goto("/questoes");
    await expect(page).toHaveURL(/\/atividades\/matematica\/mistos$/);
  });

  test("navegação agrupada abre e permite ir para subcategorias", async ({
    page,
    isMobile,
  }) => {
    await page.goto("/");

    if (isMobile) {
      await expect(page.locator(".bottom-nav")).toBeVisible();
      await page.getByRole("button", { name: "Abrir menu de categorias" }).click();
      await expect(page.locator(".drawer-root.open")).toBeVisible();
      const drawer = page.locator(".category-drawer");
      const olimpToggle = drawer.getByRole("button", { name: "Olimpíadas" });
      await expect(olimpToggle).toHaveAttribute("aria-expanded", "false");
      await olimpToggle.click();
      await expect(olimpToggle).toHaveAttribute("aria-expanded", "true");
      await expect(page).toHaveURL(/\/$/);
      await drawer.getByRole("link", { name: "Mandacaru" }).click();
      await expect(page).toHaveURL(/\/olimpiadas\/mandacaru$/);
      await expect(
        page.getByRole("heading", { name: /Mandacaru/i })
      ).toBeVisible();
    } else {
      const sidebar = page.locator(".lxp-sidebar");
      await expect(sidebar).toBeVisible();
      await sidebar.getByRole("link", { name: "Matemática" }).click();
      await expect(page).toHaveURL(/\/atividades\/matematica$/);
      await expect(
        page.getByRole("heading", { name: "Matemática", exact: true })
      ).toBeVisible();
    }
  });
});
