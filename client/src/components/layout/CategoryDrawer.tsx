import { useEffect, useRef, useState } from "react";
import { LuChevronDown, LuX } from "react-icons/lu";
import { Link, useLocation } from "react-router-dom";
import {
  ACCOUNT_LINKS,
  INSTITUTIONAL_LINKS,
  NAV_GROUPS,
} from "../../config/navigation";
import { useAuth } from "../../context/AuthContext";
import { BrandLogo } from "../BrandLogo";
import { ComingSoonBadge } from "../common/ComingSoonBadge";
import { NavIcon } from "../common/NavIcon";

interface CategoryDrawerProps {
  open: boolean;
  onClose: () => void;
}

export function CategoryDrawer({ open, onClose }: CategoryDrawerProps) {
  const location = useLocation();
  const { user, logout } = useAuth();
  const [expanded, setExpanded] = useState<Record<string, boolean>>({});
  const rootRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (
      !open &&
      rootRef.current &&
      document.activeElement instanceof HTMLElement &&
      rootRef.current.contains(document.activeElement)
    ) {
      document.activeElement.blur();
    }
  }, [open]);

  useEffect(() => {
    onClose();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [location.pathname]);

  useEffect(() => {
    if (!open) return;

    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") onClose();
    }
    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    document.addEventListener("keydown", handleKeyDown);

    return () => {
      document.body.style.overflow = previousOverflow;
      document.removeEventListener("keydown", handleKeyDown);
    };
  }, [open, onClose]);

  function toggleGroup(id: string) {
    setExpanded((prev) => ({ ...prev, [id]: !prev[id] }));
  }

  return (
    <div
      ref={rootRef}
      className={`drawer-root${open ? " open" : ""}`}
      aria-hidden={!open}
      inert={!open}
    >
      <button
        type="button"
        className="drawer-backdrop"
        onClick={onClose}
        tabIndex={open ? 0 : -1}
        aria-label="Fechar menu"
      />

      <aside
        className="category-drawer"
        role="dialog"
        aria-modal="true"
        aria-label="Menu de navegação por categorias"
      >
        <div className="drawer-header">
          <Link to="/" onClick={onClose} aria-label="PreparOlímpia — Página inicial">
            <BrandLogo small />
          </Link>
          <button
            type="button"
            className="drawer-close-btn"
            onClick={onClose}
            aria-label="Fechar menu"
          >
            <LuX aria-hidden="true" />
          </button>
        </div>

        <div className="drawer-scroll">
          <Link
            to="/"
            className={`drawer-direct-link${location.pathname === "/" ? " active" : ""}`}
            onClick={onClose}
          >
            <NavIcon name="home" className="drawer-item-icon" />
            <span>Início</span>
          </Link>

          <div className="drawer-groups">
            {NAV_GROUPS.map((group) => {
              const isOpen = !!expanded[group.id];
              return (
                <div key={group.id} className="drawer-group">
                  <button
                    type="button"
                    className={`drawer-group-toggle${isOpen ? " open" : ""}`}
                    onClick={() => toggleGroup(group.id)}
                    aria-expanded={isOpen}
                    aria-controls={`drawer-sub-${group.id}`}
                  >
                    <NavIcon name={group.icon} className="drawer-group-icon" />
                    <span className="drawer-group-label">{group.label}</span>
                    {group.comingSoon && <ComingSoonBadge compact />}
                    <LuChevronDown className="drawer-accordion-chevron" aria-hidden="true" />
                  </button>

                  {isOpen && (
                    <ul id={`drawer-sub-${group.id}`} className="drawer-sublist">
                      {group.items.map((item) => {
                        const isActive = location.pathname === item.to;
                        return (
                          <li key={item.to}>
                            <Link
                              to={item.to}
                              className={`drawer-sublink${isActive ? " active" : ""}`}
                              onClick={onClose}
                            >
                              <NavIcon name={item.icon} className="drawer-sub-icon" />
                              <span>{item.label}</span>
                              {item.comingSoon && <ComingSoonBadge compact />}
                            </Link>
                          </li>
                        );
                      })}
                    </ul>
                  )}
                </div>
              );
            })}
          </div>

          <div className="drawer-section-divider" />
          <p className="drawer-section-label">Minha Conta</p>
          <ul className="drawer-flat-list">
            {ACCOUNT_LINKS.map((item) => (
              <li key={item.to}>
                <Link to={item.to} className="drawer-sublink" onClick={onClose}>
                  <NavIcon name={item.icon} className="drawer-sub-icon" />
                  <span>
                    {item.to === "/entrar" && user
                      ? `Conta (${user.name.split(" ")[0]})`
                      : item.label}
                  </span>
                  {item.comingSoon && <ComingSoonBadge compact />}
                </Link>
              </li>
            ))}
            {user && (
              <li>
                <button
                  type="button"
                  className="drawer-logout-btn"
                  onClick={() => {
                    logout();
                    onClose();
                  }}
                >
                  Sair da conta
                </button>
              </li>
            )}
          </ul>

          <div className="drawer-section-divider" />
          <p className="drawer-section-label">Institucional</p>
          <ul className="drawer-flat-list">
            {INSTITUTIONAL_LINKS.map((item) => (
              <li key={item.to}>
                <Link to={item.to} className="drawer-sublink" onClick={onClose}>
                  <NavIcon name={item.icon} className="drawer-sub-icon" />
                  <span>{item.label}</span>
                  {item.comingSoon && <ComingSoonBadge compact />}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </aside>
    </div>
  );
}
