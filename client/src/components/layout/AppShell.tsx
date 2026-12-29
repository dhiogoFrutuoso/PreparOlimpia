import { useEffect, useState } from "react";
import { Link, Outlet, useLocation } from "react-router-dom";
import { BrandLogo } from "../BrandLogo";
import { OfflineBanner } from "../common/OfflineBanner";
import { BottomNav } from "./BottomNav";
import { CategoryDrawer } from "./CategoryDrawer";
import { Sidebar } from "./Sidebar";
import { TopBar } from "./TopBar";

export function AppShell() {
  const location = useLocation();
  const [menuOpen, setMenuOpen] = useState(false);
  const isLanding = location.pathname === "/";

  useEffect(() => {
    const prefersReducedMotion =
      typeof window !== "undefined" &&
      typeof window.matchMedia === "function" &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.scrollTo({ top: 0, behavior: prefersReducedMotion ? "auto" : "smooth" });
  }, [location.pathname]);

  return (
    <>
      <a href="#main-content" className="skip-link">
        Pular para o conteúdo
      </a>

      <div className="lxp-shell">
        <TopBar onOpenMenu={() => setMenuOpen(true)} isMenuOpen={menuOpen} />
        <OfflineBanner />

        <div className="lxp-body">
          <Sidebar />

          <div className="lxp-workspace">
            <main
              id="main-content"
              tabIndex={-1}
              className={`content-area lxp-main${isLanding ? " is-landing" : ""}`}
            >
              <Outlet />
            </main>

            <footer className="site-footer lxp-footer">
              <div className="lxp-footer-inner">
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
                  Iniciativa educacional gratuita e sem fins lucrativos. Links diretos para portais oficiais: Mandacaru, Canguru de Matemática Brasil, OBMEP/IMPA, OBM, Cactus, OMIF, OBA e OBAFOG.
                </p>
              </div>
            </footer>
          </div>
        </div>
      </div>

      <CategoryDrawer open={menuOpen} onClose={() => setMenuOpen(false)} />
      <BottomNav onOpenMenu={() => setMenuOpen(true)} isMenuOpen={menuOpen} />
    </>
  );
}
