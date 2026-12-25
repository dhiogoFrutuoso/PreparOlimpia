import { useEffect, useRef, useState } from "react";
import { Link, NavLink, useLocation } from "react-router-dom";
import { NAV_GROUPS } from "../../config/navigation";
import { useAuth } from "../../context/AuthContext";
import { BrandLogo } from "../BrandLogo";
import { ComingSoonBadge } from "../common/ComingSoonBadge";
import { NavIcon } from "../common/NavIcon";

interface TopBarProps {
  onOpenMenu: () => void;
  isMenuOpen: boolean;
}

export function TopBar({ onOpenMenu, isMenuOpen }: TopBarProps) {
  const { user, logout } = useAuth();
  const location = useLocation();
  const [desktopMenuOpen, setDesktopMenuOpen] = useState(false);
  const dropdownRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    setDesktopMenuOpen(false);
  }, [location.pathname]);

  useEffect(() => {
    function handleOutsideClick(event: MouseEvent) {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target as Node)) {
        setDesktopMenuOpen(false);
      }
    }
    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") setDesktopMenuOpen(false);
    }

    if (desktopMenuOpen) {
      document.addEventListener("mousedown", handleOutsideClick);
      document.addEventListener("keydown", handleKeyDown);
    }
    return () => {
      document.removeEventListener("mousedown", handleOutsideClick);
      document.removeEventListener("keydown", handleKeyDown);
    };
  }, [desktopMenuOpen]);

  const firstName = user?.name.split(" ")[0] ?? "";

  return (
    <header className="site-header">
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
          <BrandLogo small />
        </Link>

        <div className="mobile-auth-slot">
          {user ? (
            <Link to="/entrar" className="mobile-user-avatar" aria-label={`Conta de ${firstName}`}>
              {firstName.slice(0, 1).toUpperCase()}
            </Link>
          ) : (
            <Link to="/entrar" className="btn-auth-pill compact">
              Entrar
            </Link>
          )}
        </div>
      </div>

      {/* Desktop Header */}
      <div className="desktop-header-inner">
        <div className="header-top-row">
          <Link to="/" className="brand-logo" aria-label="PreparOlímpia — Página inicial">
            <BrandLogo />
          </Link>

          <div className="auth-corner">
            {user ? (
              <div className="user-chip">
                <span>Olá, {firstName}</span>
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

        <nav className="pill-nav desktop-pill-nav" aria-label="Navegação principal">
          <div className="nav-dropdown-wrap" ref={dropdownRef}>
            <button
              type="button"
              className={`nav-link nav-menu-trigger${desktopMenuOpen ? " open" : ""}`}
              onClick={() => setDesktopMenuOpen((prev) => !prev)}
              aria-expanded={desktopMenuOpen}
              aria-haspopup="true"
            >
              <NavIcon name="menu" />
              <span>Categorias</span>
            </button>

            {desktopMenuOpen && (
              <div className="grouped-dropdown" role="menu" aria-label="Menu agrupado de categorias">
                {NAV_GROUPS.map((group) => (
                  <div key={group.id} className="dropdown-group">
                    <Link
                      to={group.to}
                      className="dropdown-group-title"
                      onClick={() => setDesktopMenuOpen(false)}
                    >
                      <NavIcon name={group.icon} className="dropdown-group-icon" />
                      <span>{group.label}</span>
                      {group.comingSoon && <ComingSoonBadge compact />}
                    </Link>
                    <ul className="dropdown-sublist">
                      {group.items.map((item) => (
                        <li key={item.to}>
                          <Link
                            to={item.to}
                            className="dropdown-subitem"
                            onClick={() => setDesktopMenuOpen(false)}
                          >
                            <NavIcon name={item.icon} className="dropdown-sub-icon" />
                            <span>{item.label}</span>
                            {item.comingSoon && <ComingSoonBadge compact />}
                          </Link>
                        </li>
                      ))}
                    </ul>
                  </div>
                ))}
              </div>
            )}
          </div>

          <span className="nav-sep" aria-hidden="true" />
          <NavLink to="/" end className="nav-link">
            <NavIcon name="home" />
            <span>Início</span>
          </NavLink>
          <span className="nav-sep" aria-hidden="true" />
          <NavLink to="/trilhas" className="nav-link">
            <NavIcon name="route" />
            <span>Trilhas</span>
          </NavLink>
          <span className="nav-sep" aria-hidden="true" />
          <NavLink to="/olimpiadas" className="nav-link">
            <NavIcon name="trophy" />
            <span>Olimpíadas</span>
          </NavLink>
          <span className="nav-sep" aria-hidden="true" />
          <NavLink to="/atividades" className="nav-link">
            <NavIcon name="book" />
            <span>Atividades</span>
          </NavLink>
          <span className="nav-sep" aria-hidden="true" />
          <NavLink to="/sobre" className="nav-link">
            <NavIcon name="info" />
            <span>Sobre</span>
          </NavLink>
          <span className="nav-sep" aria-hidden="true" />
          <NavLink to="/contato" className="nav-link">
            <NavIcon name="mail" />
            <span>Contato</span>
          </NavLink>
        </nav>
      </div>
    </header>
  );
}
