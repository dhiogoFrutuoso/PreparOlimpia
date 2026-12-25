import { LuArrowLeft, LuArrowRight } from "react-icons/lu";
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

      <header className="page-intro">
        <div className="page-intro-title-row">
          <span className="page-intro-icon" aria-hidden="true">
            <NavIcon name={icon} className="category-icon" />
          </span>
          <ComingSoonBadge label="Em breve" />
        </div>
        <h1>{title}</h1>
        <p>{description}</p>
      </header>

      <div className="paper-band compact-band">
        <h2>O que vai entrar nesta área</h2>
        <ul className="paper-check-list">
          {plannedFeatures.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      </div>

      <div className="soon-actions left-aligned">
        <Link to={backTo} className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>{backLabel}</span>
        </Link>
        <Link to="/olimpiadas" className="btn-gold">
          <span>Explorar Olimpíadas</span>
          <LuArrowRight className="inline-icon" aria-hidden="true" />
        </Link>
      </div>
    </section>
  );
}
