import { expect, test } from "@playwright/test";

const CORE_ROUTES = [
  "/",
  "/trilhas",
  "/olimpiadas",
  "/olimpiadas/obmep",
  "/olimpiadas/oba",
  "/atividades",
  "/atividades/matematica",
  "/atividades/astronomia",
  "/atividades/matematica/mistos",
  "/sobre",
  "/contato",
];

test.describe("PreparOlímpia — Smoke & Responsividade", () => {
  test("rotas principais carregam sem overflow horizontal e sem erros de console", async ({
    page,
  }) => {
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
      await page.locator(".category-drawer").getByRole("link", { name: "Olimpíadas" }).click();
      await expect(page).toHaveURL(/\/olimpiadas$/);
      await expect(
        page.getByRole("heading", { name: "Astronomia e Foguetes" })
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
