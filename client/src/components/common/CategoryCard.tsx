import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import type { NavIconName } from "../../config/navigation";
import { ComingSoonBadge } from "./ComingSoonBadge";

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
  comingSoon = false,
  ctaLabel,
  variant = "light",
}: CategoryCardProps) {
  return (
    <Link
      to={to}
      className={`category-card category-card-${variant}${comingSoon ? " is-soon" : ""}`}
    >
      <div className="category-card-body">
        <h3>
          <span>{title}</span>
          {comingSoon && <ComingSoonBadge compact />}
        </h3>
        {description && <p>{description}</p>}
      </div>

      <span className="category-card-arrow" aria-hidden="true">
        <span>{ctaLabel || (comingSoon ? "Ver detalhes" : "Abrir")}</span>
        <LuArrowRight className="arrow-glyph inline-icon" />
      </span>
    </Link>
  );
}
