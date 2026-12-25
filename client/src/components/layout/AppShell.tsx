import { useEffect, useState } from "react";
import { Link, Outlet, useLocation } from "react-router-dom";
import { BrandLogo } from "../BrandLogo";
import { BottomNav } from "./BottomNav";
import { CategoryDrawer } from "./CategoryDrawer";
import { TopBar } from "./TopBar";

export function AppShell() {
  const location = useLocation();
  const [menuOpen, setMenuOpen] = useState(false);

  useEffect(() => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  }, [location.pathname]);

  return (
    <>
      <div className="bg-decor" aria-hidden="true">
        <div className="bg-wave bg-wave-top" />
        <div className="bg-wave bg-wave-bottom" />
        <span className="math-glyph g1">π</span>
        <span className="math-glyph g2">Σ</span>
        <span className="math-glyph g3">△</span>
        <span className="math-glyph g4">+</span>
        <span className="math-glyph g5">√x</span>
        <span className="math-glyph g6">∑</span>
        <span className="math-glyph g7">π</span>
        <span className="math-glyph g8">∫</span>
        <span className="math-glyph g9">≠</span>
        <span className="math-glyph g10">α</span>
      </div>

      <div className="page-shell">
        <TopBar onOpenMenu={() => setMenuOpen(true)} isMenuOpen={menuOpen} />

        <main className="content-area">
          <Outlet />
        </main>

        <footer className="site-footer">
          <Link to="/" className="footer-logo" aria-label="Voltar ao início">
            <BrandLogo small />
          </Link>
          <div className="footer-links">
            <Link to="/sobre">Sobre</Link>
            <Link to="/contato">Contato</Link>
            <Link to="/privacidade">Privacidade</Link>
            <Link to="/termos">Termos</Link>
          </div>
          <p className="footer-note">
            Plataforma educacional gratuita • Curadoria de links oficiais: Mandacaru, Canguru de Matemática Brasil, OBMEP/IMPA, OBM e em breve OBA/OBAFOG.
          </p>
        </footer>
      </div>

      <CategoryDrawer open={menuOpen} onClose={() => setMenuOpen(false)} />
      <BottomNav onOpenMenu={() => setMenuOpen(true)} isMenuOpen={menuOpen} />
    </>
  );
}
