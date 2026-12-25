import { Link, useLocation } from "react-router-dom";
import { BOTTOM_NAV_ITEMS } from "../../config/navigation";
import { NavIcon } from "../common/NavIcon";

interface BottomNavProps {
  onOpenMenu: () => void;
  isMenuOpen: boolean;
}

export function BottomNav({ onOpenMenu, isMenuOpen }: BottomNavProps) {
  const location = useLocation();

  return (
    <nav className="bottom-nav" aria-label="Navegação rápida mobile">
      {BOTTOM_NAV_ITEMS.map((item) => {
        if (item.isMenu) {
          return (
            <button
              key={item.label}
              type="button"
              className={`bottom-nav-item${isMenuOpen ? " active" : ""}`}
              onClick={onOpenMenu}
              aria-expanded={isMenuOpen}
            >
              <NavIcon name={item.icon} className="bottom-nav-icon" />
              <span>{item.label}</span>
            </button>
          );
        }

        const to = item.to || "/";
        const isActive =
          to === "/"
            ? location.pathname === "/"
            : Boolean(
                item.matchPrefixes?.some((prefix) =>
                  location.pathname.startsWith(prefix)
                )
              );

        return (
          <Link
            key={item.label}
            to={to}
            className={`bottom-nav-item${isActive ? " active" : ""}`}
            aria-current={isActive ? "page" : undefined}
          >
            <NavIcon name={item.icon} className="bottom-nav-icon" />
            <span>{item.label}</span>
          </Link>
        );
      })}
    </nav>
  );
}
