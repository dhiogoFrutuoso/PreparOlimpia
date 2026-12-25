import { Link } from "react-router-dom";
import type { NavIconName } from "../../config/navigation";
import { Breadcrumb, type BreadcrumbItem } from "../layout/Breadcrumb";
import { ComingSoonBadge } from "./ComingSoonBadge";
import { NavIcon } from "./NavIcon";

interface ComingSoonPageProps {
  title: string;
  description: string;
  icon: NavIconName;
  plannedFeatures: string[];
  breadcrumbs: BreadcrumbItem[];
  backTo: string;
  backLabel: string;
}

export function ComingSoonPage({
  title,
  description,
  icon,
  plannedFeatures,
  breadcrumbs,
  backTo,
  backLabel,
}: ComingSoonPageProps) {
  return (
    <section className="view active">
      <Breadcrumb items={breadcrumbs} />

      <div className="olympiad-hero centered-hero soon-hero">
        <div className="soon-icon-orb" aria-hidden="true">
          <NavIcon name={icon} className="soon-icon-svg" />
        </div>
        <div>
          <ComingSoonBadge label="Em breve" />
          <h1>{title}</h1>
          <p className="hero-subline">{description}</p>
        </div>
      </div>

      <div className="glass-panel narrow-panel">
        <h2 className="section-heading">O que vai entrar aqui</h2>
        <ul className="info-list">
          {plannedFeatures.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      </div>

      <div className="soon-actions">
        <Link to={backTo} className="btn-back">
          ← {backLabel}
        </Link>
        <Link to="/olimpiadas" className="btn-gold">
          <span>Explorar Olimpíadas</span>
          <span aria-hidden="true">›</span>
        </Link>
      </div>
    </section>
  );
}
