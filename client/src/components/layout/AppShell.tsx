import { useEffect, useState } from "react";
import { Link, Outlet, useLocation } from "react-router-dom";
import { BrandLogo } from "../BrandLogo";
import { OfflineBanner } from "../common/OfflineBanner";
import { BottomNav } from "./BottomNav";
import { CategoryDrawer } from "./CategoryDrawer";
import { TopBar } from "./TopBar";

export function AppShell() {
  const location = useLocation();
  const [menuOpen, setMenuOpen] = useState(false);

  useEffect(() => {
    const prefersReducedMotion =
      typeof window !== "undefined" &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.scrollTo({ top: 0, behavior: prefersReducedMotion ? "auto" : "smooth" });
  }, [location.pathname]);

  return (
    <>
      <div className="bg-decor" aria-hidden="true">
        <div className="bg-grid-pattern" />
        <span className="math-glyph g1">π</span>
        <span className="math-glyph g2">Σ</span>
        <span className="math-glyph g3">△</span>
        <span className="math-glyph g5">√x</span>
        <span className="math-glyph g8">∫</span>
        <span className="math-glyph g10">α</span>
      </div>

      <div className="page-shell">
        <TopBar onOpenMenu={() => setMenuOpen(true)} isMenuOpen={menuOpen} />
        <OfflineBanner />

        <main className="content-area">
          <Outlet />
        </main>

        <footer className="site-footer">
          <div className="footer-top">
            <Link to="/" className="footer-logo" aria-label="Voltar ao início">
              <BrandLogo small light />
            </Link>
            <nav className="footer-links" aria-label="Links do rodapé">
              <Link to="/sobre">Sobre</Link>
              <Link to="/contato">Contato</Link>
              <Link to="/privacidade">Privacidade</Link>
              <Link to="/termos">Termos</Link>
            </nav>
          </div>
          <p className="footer-note">
            Plataforma gratuita de estudo. Links diretos para portais oficiais: Mandacaru, Canguru de Matemática Brasil, OBMEP/IMPA, OBM, Cactus, OMIF, OBA e OBAFOG.
          </p>
        </footer>
      </div>

      <CategoryDrawer open={menuOpen} onClose={() => setMenuOpen(false)} />
      <BottomNav onOpenMenu={() => setMenuOpen(true)} isMenuOpen={menuOpen} />
    </>
  );
}
