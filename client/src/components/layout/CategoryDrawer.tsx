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

const FOCUSABLE_SELECTOR = [
  'a[href]:not([tabindex="-1"])',
  'button:not([disabled]):not([tabindex="-1"])',
  'input:not([disabled]):not([tabindex="-1"])',
  'select:not([disabled]):not([tabindex="-1"])',
  'textarea:not([disabled]):not([tabindex="-1"])',
  '[tabindex]:not([tabindex="-1"])',
].join(", ");

function getFocusableElements(container: HTMLElement | null): HTMLElement[] {
  if (!container) return [];
  return Array.from(
    container.querySelectorAll<HTMLElement>(FOCUSABLE_SELECTOR)
  ).filter((el) => {
    if (el.hasAttribute("disabled")) return false;
    if (el.getAttribute("aria-hidden") === "true") return false;
    const style = window.getComputedStyle(el);
    return style.display !== "none" && style.visibility !== "hidden";
  });
}

export function CategoryDrawer({ open, onClose }: CategoryDrawerProps) {
  const location = useLocation();
  const { user, logout } = useAuth();
  const [expanded, setExpanded] = useState<Record<string, boolean>>({});
  const rootRef = useRef<HTMLDivElement>(null);
  const drawerRef = useRef<HTMLElement>(null);
  const triggerRef = useRef<HTMLElement | null>(null);
  const wasOpenRef = useRef(false);
  const closedByNavigationRef = useRef(false);

  useEffect(() => {
    if (open) {
      closedByNavigationRef.current = true;
      onClose();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [location.pathname]);

  useEffect(() => {
    if (open && !wasOpenRef.current) {
      closedByNavigationRef.current = false;
      triggerRef.current =
        document.activeElement instanceof HTMLElement
          ? document.activeElement
          : null;

      const focusInitialControl = () => {
        const focusables = getFocusableElements(drawerRef.current);
        if (focusables.length > 0) {
          focusables[0].focus();
        } else {
          drawerRef.current?.focus();
        }
      };

      focusInitialControl();
      const rafId = window.requestAnimationFrame(() => {
        if (!drawerRef.current?.contains(document.activeElement)) {
          focusInitialControl();
        }
      });

      wasOpenRef.current = true;
      return () => window.cancelAnimationFrame(rafId);
    }

    if (!open && wasOpenRef.current) {
      wasOpenRef.current = false;

      if (
        rootRef.current &&
        document.activeElement instanceof HTMLElement &&
        rootRef.current.contains(document.activeElement)
      ) {
        document.activeElement.blur();
      }

      if (!closedByNavigationRef.current) {
        const trigger = triggerRef.current;
        if (trigger && trigger.isConnected) {
          window.requestAnimationFrame(() => {
            if (trigger.isConnected) {
              trigger.focus();
            }
          });
        }
      }
      triggerRef.current = null;
      closedByNavigationRef.current = false;
    }

    return undefined;
  }, [open]);

  useEffect(() => {
    if (!open) return;

    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") {
        event.preventDefault();
        onClose();
        return;
      }

      if (event.key === "Tab") {
        const focusables = getFocusableElements(drawerRef.current);
        if (focusables.length === 0) {
          event.preventDefault();
          return;
        }

        const first = focusables[0];
        const last = focusables[focusables.length - 1];
        const active = document.activeElement as HTMLElement | null;

        if (event.shiftKey) {
          if (!active || active === first || !drawerRef.current?.contains(active)) {
            event.preventDefault();
            last.focus();
          }
        } else if (!active || active === last || !drawerRef.current?.contains(active)) {
          event.preventDefault();
          first.focus();
        }
      }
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
        tabIndex={-1}
        aria-label="Fechar menu"
      />

      <aside
        ref={drawerRef}
        className="category-drawer"
        role="dialog"
        aria-modal="true"
        aria-label="Menu de navegação por categorias"
        tabIndex={-1}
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
            {user?.role === "admin" && (
              <li>
                <Link
                  to="/admin"
                  className={`drawer-sublink${location.pathname === "/admin" ? " active" : ""}`}
                  onClick={onClose}
                >
                  <NavIcon name="shield" className="drawer-sub-icon" />
                  <span>Admin</span>
                </Link>
              </li>
            )}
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
