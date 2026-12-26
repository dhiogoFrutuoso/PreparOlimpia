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

export function CactusEmblem({ className = "olympiad-logo-img" }: LogoProps) {
  return (
    <svg
      viewBox="0 0 120 120"
      className={className}
      role="img"
      aria-label="Olimpíada Cactus de Matemática"
    >
      <rect width="120" height="120" rx="22" fill="#0e2458" />
      <rect x="6" y="6" width="108" height="108" rx="18" fill="none" stroke="#f2b318" strokeWidth="2.5" />
      <path
        d="M60 28v54M45 48v10c0 6 5 10 11 10h4M75 42v12c0 6-5 10-11 10h-4"
        fill="none"
        stroke="#f2b318"
        strokeWidth="7"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      <text
        x="60"
        y="102"
        textAnchor="middle"
        fill="#f4f7fc"
        fontSize="14"
        fontWeight="800"
        fontFamily="Plus Jakarta Sans, sans-serif"
        letterSpacing="1.6"
      >
        CACTUS
      </text>
    </svg>
  );
}

export function OmifEmblem({ className = "olympiad-logo-img" }: LogoProps) {
  return (
    <svg
      viewBox="0 0 120 120"
      className={className}
      role="img"
      aria-label="OMIF — Olimpíada de Matemática das Instituições Federais"
    >
      <rect width="120" height="120" rx="22" fill="#163a84" />
      <path d="M22 84L60 24L98 84Z" fill="none" stroke="#f2b318" strokeWidth="4" strokeLinejoin="round" />
      <circle cx="60" cy="60" r="9" fill="#f2b318" />
      <text
        x="60"
        y="106"
        textAnchor="middle"
        fill="#f4f7fc"
        fontSize="18"
        fontWeight="800"
        fontFamily="Plus Jakarta Sans, sans-serif"
        letterSpacing="2"
      >
        OMIF
      </text>
    </svg>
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
