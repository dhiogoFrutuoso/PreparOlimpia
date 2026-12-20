import { Link, NavLink, Outlet, useLocation } from "react-router-dom";
import { useEffect } from "react";
import { BrandLogo } from "./BrandLogo";
import { useAuth } from "../context/AuthContext";

export function Layout() {
  const location = useLocation();
  const { user, logout } = useAuth();

  const isNivel3Group =
    location.pathname === "/nivel-3" ||
    location.pathname === "/obmep" ||
    location.pathname === "/obm";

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
        <header className="site-header">
          <div className="header-top-row">
            <Link to="/" className="brand-logo" aria-label="PreparOlímpia — Página inicial">
              <BrandLogo />
            </Link>
            <div className="auth-corner">
              {user ? (
                <div className="user-chip">
                  <span>Olá, {user.name.split(" ")[0]}</span>
                  <button type="button" className="btn-chip-logout" onClick={logout}>
                    Sair
                  </button>
                </div>
              ) : (
                <Link to="/entrar" className="btn-auth-pill">
                  Entrar
                </Link>
              )}
            </div>
          </div>

          <nav className="pill-nav" aria-label="Navegação principal">
            <NavLink to="/" end className="nav-link">
              <svg className="nav-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                <path d="M12 3.2 3 10.6v10.2h6.2v-6.2h5.6v6.2H21V10.6L12 3.2z" />
              </svg>
              <span>Início</span>
            </NavLink>
            <span className="nav-sep" aria-hidden="true" />
            <NavLink to="/nivel-1" className="nav-link">
              <svg className="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6" />
                <path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18" />
                <path d="M4 22h16" />
                <path d="M18 2H6v7a6 6 0 0 0 12 0V2Z" />
              </svg>
              <span>Nível 1</span>
            </NavLink>
            <span className="nav-sep" aria-hidden="true" />
            <NavLink to="/nivel-2" className="nav-link">
              <svg className="nav-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                <path d="M19.5 6.8c-.4-.3-1-.2-1.4-.1l-1.8-.9-.6-1.9c-.1-.4-.6-.5-.9-.2l-1.1 1.4-2.5 2.5c-.9.9-1.9 1.6-3.2 1.8l-3.9.6c-.9.1-1.6.9-1.6 1.8 0 .7.4 1.3 1 1.6l3.4 1.6-1.8 4.4c-.2.5.1 1 .6 1.1h2.9c.4 0 .7-.2.9-.5l1.6-3 2.5 1.1 1.7 3.8c.2.4.7.6 1.1.4.4-.2.6-.7.4-1.1l-1.5-4.3c.7-1.2 1.2-2.6 1.3-4.1.1-1.2.9-2.2 2-2.7l1-.4c.4-.2.6-.7.4-1.1-.1-.4-.3-.7-.5-.9Z" />
              </svg>
              <span>Nível 2</span>
            </NavLink>
            <span className="nav-sep" aria-hidden="true" />
            <Link
              to="/nivel-3"
              className={`nav-link${isNivel3Group ? " active" : ""}`}
              aria-current={isNivel3Group ? "page" : undefined}
            >
              <svg className="nav-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                <path d="M7 3h10v2h3v2.5A4.5 4.5 0 0 1 15.8 12 5 5 0 0 1 13 14.6V18h3.5v2.5h-9V18H11v-3.4A5 5 0 0 1 8.2 12 4.5 4.5 0 0 1 4 7.5V5h3V3Z" />
              </svg>
              <span>Nível 3</span>
            </Link>
            <span className="nav-sep" aria-hidden="true" />
            <NavLink to="/questoes" className="nav-link">
              <svg className="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20" />
              </svg>
              <span>Questões</span>
            </NavLink>
            <span className="nav-sep" aria-hidden="true" />
            <NavLink to="/sobre" className="nav-link">
              <svg className="nav-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                <path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2Zm1 15h-2v-6h2Zm0-8h-2V7h2Z" />
              </svg>
              <span>Sobre</span>
            </NavLink>
            <span className="nav-sep" aria-hidden="true" />
            <NavLink to="/contato" className="nav-link">
              <svg className="nav-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                <path d="M4 5h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2Zm0 2v.4l8 5.2 8-5.2V7l-8 5-8-5Z" />
              </svg>
              <span>Contato</span>
            </NavLink>
          </nav>
        </header>

        <main className="content-area">
          <Outlet />
        </main>

        <footer className="site-footer">
          <Link to="/" className="footer-logo" aria-label="Voltar ao início">
            <BrandLogo small />
          </Link>
          <p className="footer-note">
            Projeto educacional gratuito • Curadoria de links oficiais: Mandacaru, Canguru de Matemática Brasil, OBMEP/IMPA e OBM.
          </p>
        </footer>
      </div>
    </>
  );
}
