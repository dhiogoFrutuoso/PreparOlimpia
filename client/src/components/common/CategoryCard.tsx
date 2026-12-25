import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import type { NavIconName } from "../../config/navigation";
import { ComingSoonBadge } from "./ComingSoonBadge";
import { NavIcon } from "./NavIcon";

interface CategoryCardProps {
  to: string;
  title: string;
  description?: string;
  icon: NavIconName;
  comingSoon?: boolean;
  eyebrow?: string;
  ctaLabel?: string;
  variant?: "light" | "glass";
}

export function CategoryCard({
  to,
  title,
  description,
  icon,
  comingSoon = false,
  eyebrow,
  ctaLabel,
  variant = "light",
}: CategoryCardProps) {
  return (
    <Link
      to={to}
      className={`category-card category-card-${variant}${comingSoon ? " is-soon" : ""}`}
    >
      <div className="category-card-top">
        <span className="category-icon-inline" aria-hidden="true">
          <NavIcon name={icon} className="category-icon" />
        </span>
        {comingSoon && <ComingSoonBadge compact />}
      </div>

      <div className="category-card-body">
        {eyebrow && <span className="category-eyebrow">{eyebrow}</span>}
        <h3>{title}</h3>
        {description && <p>{description}</p>}
      </div>

      <span className="category-card-arrow" aria-hidden="true">
        <span>{ctaLabel || (comingSoon ? "Ver prévia" : "Acessar")}</span>
        <LuArrowRight className="arrow-glyph inline-icon" />
      </span>
    </Link>
  );
}
