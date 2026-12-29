import { expect, test } from "@playwright/test";

test.describe("PreparOlímpia — Fase 2 (SEO, PWA e Acessibilidade WCAG AA)", () => {
  test("link Pular para o conteúdo foca #main-content", async ({ page }) => {
    await page.goto("/", { waitUntil: "networkidle" });
    const skipLink = page.locator("a.skip-link");
    await expect(skipLink).toHaveAttribute("href", "#main-content");
    await expect(skipLink).toHaveText(/Pular para o conteúdo/i);

    await skipLink.focus();
    await expect(skipLink).toBeFocused();
    await skipLink.click();

    await expect(page.locator("#main-content")).toBeFocused();
  });

  test("CategoryDrawer aplica foco inicial, focus trap e devolve foco ao gatilho no mobile", async ({
    page,
    isMobile,
  }) => {
    test.skip(!isMobile, "Gaveta mobile é exibida apenas no viewport mobile.");

    await page.goto("/", { waitUntil: "networkidle" });
    const trigger = page.getByRole("button", { name: "Abrir menu de categorias" });
    await trigger.focus();
    await trigger.click();

    const drawer = page.locator(".category-drawer");
    await expect(page.locator(".drawer-root.open")).toBeVisible();

    // Foco inicial move-se para dentro da gaveta
    await expect
      .poll(async () =>
        page.evaluate(() => {
          const aside = document.querySelector(".category-drawer");
          return Boolean(aside && aside.contains(document.activeElement));
        })
      )
      .toBe(true);

    // Shift+Tab no primeiro controle envolve para o último controle dentro da gaveta
    await page.keyboard.press("Shift+Tab");
    const trappedAfterShiftTab = await page.evaluate(() => {
      const aside = document.querySelector(".category-drawer");
      return Boolean(aside && aside.contains(document.activeElement));
    });
    expect(trappedAfterShiftTab).toBe(true);

    // Tab no último controle envolve de volta para dentro da gaveta
    await page.keyboard.press("Tab");
    const trappedAfterTab = await page.evaluate(() => {
      const aside = document.querySelector(".category-drawer");
      return Boolean(aside && aside.contains(document.activeElement));
    });
    expect(trappedAfterTab).toBe(true);

    // Escape fecha a gaveta e devolve foco ao botão acionador
    await page.keyboard.press("Escape");
    await expect(page.locator(".drawer-root.open")).toHaveCount(0);
    await expect(trigger).toBeFocused();
  });

  test("canonical, og:url e og:image absoluta atualizam dinamicamente entre rotas", async ({
    page,
  }) => {
    await page.goto("/", { waitUntil: "networkidle" });
    await expect(page.locator('link[rel="canonical"]')).toHaveAttribute(
      "href",
      "https://preparolimpia.vercel.app/"
    );
    await expect(page.locator('meta[property="og:url"]')).toHaveAttribute(
      "content",
      "https://preparolimpia.vercel.app/"
    );
    await expect(page.locator('meta[property="og:image"]')).toHaveAttribute(
      "content",
      "https://preparolimpia.vercel.app/og-image.png"
    );
    await expect(page.locator('meta[property="og:image:width"]')).toHaveAttribute(
      "content",
      "1200"
    );
    await expect(page.locator('meta[property="og:image:height"]')).toHaveAttribute(
      "content",
      "630"
    );

    await page.goto("/olimpiadas/obmep", { waitUntil: "networkidle" });
    await expect(page.locator('link[rel="canonical"]')).toHaveAttribute(
      "href",
      "https://preparolimpia.vercel.app/olimpiadas/obmep"
    );
    await expect(page.locator('meta[property="og:url"]')).toHaveAttribute(
      "content",
      "https://preparolimpia.vercel.app/olimpiadas/obmep"
    );
  });

  test("assets técnicos de PWA e SEO (sw.js, og-image.png, robots.txt, sitemap.xml) estão alinhados", async ({
    request,
  }) => {
    const swRes = await request.get("/sw.js");
    expect(swRes.status()).toBe(200);
    const swText = await swRes.text();
    expect(swText).toContain("preparolimpia-static-v1");
    expect(swText).toContain('url.pathname.startsWith("/api/")');

    const ogRes = await request.get("/og-image.png");
    expect(ogRes.status()).toBe(200);
    const ogBody = await ogRes.body();
    // Assinatura PNG: 89 50 4E 47
    expect(ogBody[0]).toBe(0x89);
    expect(ogBody[1]).toBe(0x50);
    expect(ogBody[2]).toBe(0x4e);
    expect(ogBody[3]).toBe(0x47);

    const robotsRes = await request.get("/robots.txt");
    expect(robotsRes.status()).toBe(200);
    const robotsText = await robotsRes.text();
    for (const blocked of [
      "Disallow: /admin",
      "Disallow: /perfil",
      "Disallow: /trilhas/minhas",
      "Disallow: /trilhas/metas",
      "Disallow: /entrar",
      "Disallow: /esqueci-senha",
      "Disallow: /redefinir-senha",
      "Disallow: /verificar-email",
    ]) {
      expect(robotsText).toContain(blocked);
    }

    const sitemapRes = await request.get("/sitemap.xml");
    expect(sitemapRes.status()).toBe(200);
    const sitemapText = await sitemapRes.text();
    expect(sitemapText).not.toContain("/trilhas/minhas");
    expect(sitemapText).not.toContain("/trilhas/metas");
    expect(sitemapText).toContain("https://preparolimpia.vercel.app/olimpiadas/obmep");
  });
});
