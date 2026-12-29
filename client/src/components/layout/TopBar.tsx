import { Link, NavLink } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";
import { BrandLogo } from "../BrandLogo";
import { NavIcon } from "../common/NavIcon";

interface TopBarProps {
  onOpenMenu: () => void;
  isMenuOpen: boolean;
}

export function TopBar({ onOpenMenu, isMenuOpen }: TopBarProps) {
  const { user, logout } = useAuth();
  const firstName = user?.name.split(" ")[0] ?? "";

  return (
    <header className="site-header lxp-topbar">
      {/* Compact Mobile Top Bar */}
      <div className="mobile-topbar">
        <button
          type="button"
          className="topbar-menu-btn"
          onClick={onOpenMenu}
          aria-label="Abrir menu de categorias"
          aria-expanded={isMenuOpen}
        >
          <NavIcon name="menu" className="topbar-menu-icon" />
        </button>

        <Link to="/" className="mobile-brand-link" aria-label="PreparOlímpia — Página inicial">
          <BrandLogo small light />
        </Link>

        <div className="mobile-auth-slot">
          {user?.role === "admin" && (
            <NavLink
              to="/admin"
              className="mobile-admin-pill"
              aria-label="Painel Admin"
            >
              Admin
            </NavLink>
          )}
          {user ? (
            <Link to="/perfil" className="mobile-user-avatar" aria-label={`Meu perfil (${firstName})`}>
              {firstName.slice(0, 1).toUpperCase()}
            </Link>
          ) : (
            <Link to="/entrar" className="lxp-topbar-auth">
              Entrar
            </Link>
          )}
        </div>
      </div>

      {/* Desktop Full-Width Top Navbar (Estilo LXP) */}
      <div className="lxp-topbar-desktop">
        <div className="lxp-topbar-brand">
          <Link to="/" className="brand-logo" aria-label="PreparOlímpia — Página inicial">
            <BrandLogo small light />
          </Link>
        </div>

        <nav className="lxp-topbar-nav" aria-label="Navegação principal">
          <NavLink to="/" end className="lxp-nav-link">
            Início
          </NavLink>
          <NavLink to="/trilhas" className="lxp-nav-link">
            Trilhas
          </NavLink>
          <NavLink to="/olimpiadas" className="lxp-nav-link">
            Olimpíadas
          </NavLink>
          <NavLink to="/atividades" className="lxp-nav-link">
            Atividades
          </NavLink>
          <NavLink to="/sobre" className="lxp-nav-link">
            Sobre
          </NavLink>
          <NavLink to="/contato" className="lxp-nav-link">
            Contato
          </NavLink>
          {user?.role === "admin" && (
            <NavLink to="/admin" className="lxp-nav-link lxp-nav-link-admin">
              Admin
            </NavLink>
          )}
        </nav>

        <div className="lxp-topbar-account">
          {user ? (
            <div className="user-chip">
              <Link to="/perfil" className="user-chip-link">
                Olá, {firstName}
              </Link>
              <button type="button" className="btn-chip-logout" onClick={logout}>
                Sair
              </button>
            </div>
          ) : (
            <Link to="/entrar" className="lxp-topbar-auth">
              Entrar
            </Link>
          )}
        </div>
      </div>
    </header>
  );
}
