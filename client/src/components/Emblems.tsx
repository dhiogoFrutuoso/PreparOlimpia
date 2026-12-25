interface LogoProps {
  className?: string;
  onDark?: boolean;
}

export function MandacaruEmblem({ className = "olympiad-logo-img" }: LogoProps) {
  return (
    <img
      src="/logos/mandacaru.png"
      alt="Olimpíada Mandacaru de Matemática"
      className={className}
      loading="lazy"
      decoding="async"
    />
  );
}

export function CanguruEmblem({ className = "olympiad-logo-img" }: LogoProps) {
  return (
    <img
      src="/logos/canguru.webp"
      alt="Canguru de Matemática Brasil"
      className={className}
      loading="lazy"
      decoding="async"
    />
  );
}

export function ObmepLogo({ className = "olympiad-logo-img", onDark = false }: LogoProps) {
  return (
    <img
      src="/logos/obmep.png"
      alt="OBMEP — Olimpíada Brasileira de Matemática das Escolas Públicas"
      className={`${className}${onDark ? " logo-on-dark" : " logo-obmep-light"}`}
      loading="lazy"
      decoding="async"
    />
  );
}

export function ObmLogo({ className = "olympiad-logo-img" }: LogoProps) {
  return (
    <img
      src="/logos/obm.png"
      alt="OBM — Olimpíada Brasileira de Matemática"
      className={className}
      loading="lazy"
      decoding="async"
    />
  );
}

export function ObaEmblem({ className = "olympiad-logo-img" }: LogoProps) {
  return (
    <img
      src="/logos/oba.png"
      alt="OBA — Olimpíada Brasileira de Astronomia e Astronáutica"
      className={className}
      loading="lazy"
      decoding="async"
    />
  );
}

export function ObafogEmblem({ className = "olympiad-logo-img" }: LogoProps) {
  return (
    <img
      src="/logos/obafog.png"
      alt="OBAFOG — Olimpíada Brasileira de Foguetes"
      className={className}
      loading="lazy"
      decoding="async"
    />
  );
}

export function ObmepObmBadge() {
  return (
    <span className="obmep-obm-pair">
      <ObmepLogo className="mini-emblem-wide" />
      <ObmLogo className="mini-emblem-wide" />
    </span>
  );
}

export function ObmepSketch({ onDark = false }: { color?: string; onDark?: boolean }) {
  return <ObmepLogo onDark={onDark} />;
}

export function ObmInfinityLogo() {
  return <ObmLogo />;
}

export function ObmTriangleLogo() {
  return <ObmLogo />;
}
