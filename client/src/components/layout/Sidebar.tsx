import { NavLink, useLocation } from "react-router-dom";
import { NAV_GROUPS } from "../../config/navigation";
import { useAuth } from "../../context/AuthContext";
import { ComingSoonBadge } from "../common/ComingSoonBadge";
import { NavIcon } from "../common/NavIcon";

export function Sidebar() {
  const location = useLocation();
  const { user } = useAuth();

  return (
    <aside className="lxp-sidebar" aria-label="Categorias do site">
      <div className="lxp-sidebar-inner">
        {NAV_GROUPS.map((group) => (
          <div key={group.id} className="lxp-sidebar-group">
            <NavLink
              to={group.to}
              end={group.to === "/"}
              className={({ isActive }) =>
                `lxp-sidebar-heading${isActive ? " is-active" : ""}`
              }
            >
              <NavIcon name={group.icon} className="lxp-sidebar-icon" />
              <span>{group.label}</span>
              {group.comingSoon && <ComingSoonBadge compact />}
            </NavLink>

            <ul className="lxp-sidebar-list">
              {group.items.map((item) => {
                const isExact = location.pathname === item.to;
                const isPrefix =
                  item.to !== "/" &&
                  location.pathname.startsWith(`${item.to}/`);
                const active = isExact || isPrefix;

                return (
                  <li key={item.to}>
                    <NavLink
                      to={item.to}
                      className={`lxp-sidebar-link${active ? " is-active" : ""}${
                        item.comingSoon ? " is-soon" : ""
                      }`}
                    >
                      <span className="lxp-sidebar-link-text">{item.label}</span>
                      {item.comingSoon && <ComingSoonBadge compact />}
                    </NavLink>
                  </li>
                );
              })}
            </ul>
          </div>
        ))}

        {user?.role === "admin" && (
          <div className="lxp-sidebar-group">
            <NavLink
              to="/admin"
              className={({ isActive }) =>
                `lxp-sidebar-heading${isActive ? " is-active" : ""}`
              }
            >
              <NavIcon name="shield" className="lxp-sidebar-icon" />
              <span>Administração</span>
            </NavLink>
          </div>
        )}
      </div>
    </aside>
  );
}
