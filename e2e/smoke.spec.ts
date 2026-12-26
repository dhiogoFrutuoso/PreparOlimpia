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
  "/atividades/matematica/conteudos",
  "/atividades/matematica/conteudos/teoria-dos-numeros",
  "/atividades/astronomia",
  "/atividades/astronomia/oba",
  "/atividades/astronomia/oba/astronomia-ensino-medio",
  "/atividades/astronomia/obafog",
  "/atividades/matematica/mistos",
  "/sobre",
  "/contato",
  "/privacidade",
  "/termos",
  "/entrar",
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
      await page.getByRole("button", { name: "Categorias" }).click();
      await expect(page.locator(".grouped-dropdown")).toBeVisible();
      await page.locator(".grouped-dropdown").getByRole("link", { name: "Matemática" }).click();
      await expect(page).toHaveURL(/\/atividades\/matematica$/);
      await expect(
        page.getByRole("heading", { name: "Matemática", exact: true })
      ).toBeVisible();
    }
  });
});
