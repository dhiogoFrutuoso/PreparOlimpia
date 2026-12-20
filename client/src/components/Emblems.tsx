export function MandacaruEmblem({ className = "emblem-svg" }: { className?: string }) {
  return (
    <svg viewBox="0 0 110 110" className={className} role="img" aria-label="Cacto da Olimpíada Mandacaru">
      <path
        d="M 65 18 A 39 39 0 0 1 78 88"
        fill="none"
        stroke="#f7b718"
        strokeWidth="5.5"
        strokeLinecap="round"
      />
      <path
        d="M52 24a8 8 0 0 0-8 8v30h-6V46a7 7 0 0 0-14 0v18c0 8 6.5 14 14.5 14H44v14h16V70h6.5C74.5 70 81 63.5 81 55.5V40a7 7 0 0 0-14 0v14h-7V32a8 8 0 0 0-8-8Z"
        fill="#1f8a4c"
      />
    </svg>
  );
}

export function CanguruEmblem({
  color = "#eb7822",
  className = "emblem-svg",
}: {
  color?: string;
  className?: string;
}) {
  return (
    <svg viewBox="0 0 120 110" className={className} role="img" aria-label="Canguru da Olimpíada Canguru">
      <path
        d="M99 28c-3-3-7-2-10-1l-9-5-4-11c-.6-2-3-2.5-4.3-.8l-5.7 7.6-13 12c-5 4.6-10 7.6-16 8.5L18 42c-5.5.8-9.5 5.4-9.5 10.8 0 4.2 2.4 7.8 6 9.6l16 7.5-9.5 22c-1.2 2.8.8 6 3.8 6h14.5c2.2 0 4.2-1.2 5.2-3.2l8.5-15.8 12.8 5.6 9.2 19.6c1.2 2.4 4 3.4 6.4 2.2 2.4-1.2 3.3-4 2.2-6.4l-7.8-22c3.8-6.4 6.4-13.8 7-21.6.5-6.2 4.5-11.6 10.2-14l5-2.2c2.2-1 3.3-3.5 2.4-5.7-.6-1.5-1.5-2.6-2.5-3.6Z"
        fill={color}
      />
    </svg>
  );
}

export function ObmepObmBadge() {
  return (
    <svg viewBox="0 0 150 96" className="emblem-svg" role="img" aria-label="OBMEP e OBM">
      <path d="M 108 18 Q 138 28 112 52" fill="none" stroke="#1670c7" strokeWidth="3.2" strokeLinecap="round" />
      <circle cx="122" cy="40" r="3.5" fill="#f7b718" />
      <text
        x="72"
        y="38"
        textAnchor="middle"
        fontFamily="Montserrat, sans-serif"
        fontWeight="900"
        fontSize="27"
        fill="#0d2b6b"
      >
        OBMEP
      </text>
      <path
        d="M 42 54 Q 20 72 48 80 Q 68 85 95 79"
        fill="none"
        stroke="#1670c7"
        strokeWidth="3"
        strokeLinecap="round"
      />
      <text
        x="78"
        y="75"
        textAnchor="middle"
        fontFamily="Montserrat, sans-serif"
        fontWeight="900"
        fontSize="27"
        fill="#0d2b6b"
      >
        OBM
      </text>
    </svg>
  );
}

export function ObmepSketch({ color = "#0e1e3f" }: { color?: string }) {
  return (
    <svg viewBox="0 0 120 110" aria-hidden="true">
      <text x="16" y="42" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="30" fill={color}>U</text>
      <text x="42" y="38" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="24" fill={color}>N</text>
      <text x="66" y="40" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="28" fill={color}>T</text>
      <text x="86" y="34" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="22" fill={color}>7</text>
      <text x="16" y="72" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="30" fill={color}>2</text>
      <text x="42" y="64" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="24" fill={color === "#ffffff" ? "#f7b718" : color}>÷</text>
      <text x="56" y="74" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="28" fill={color}>0</text>
      <text x="80" y="72" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="30" fill={color}>3</text>
      <text x="28" y="98" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="26" fill={color}>1</text>
      <text x="52" y="96" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="22" fill={color}>&gt;</text>
      <text x="72" y="98" fontFamily="Plus Jakarta Sans, sans-serif" fontWeight="700" fontSize="26" fill={color}>1</text>
    </svg>
  );
}

export function ObmInfinityLogo() {
  return (
    <svg viewBox="0 0 130 96" aria-hidden="true">
      <path
        d="M22 44 C22 22, 52 22, 65 44 C78 66, 108 66, 108 44 C108 22, 78 22, 65 44 C52 66, 22 66, 22 44 Z"
        fill="none"
        stroke="#0d2b6b"
        strokeWidth="8"
        strokeLinecap="round"
      />
      <path
        d="M22 44 C22 28, 38 22, 52 31"
        fill="none"
        stroke="#f7b718"
        strokeWidth="6.5"
        strokeLinecap="round"
      />
      <text
        x="65"
        y="88"
        textAnchor="middle"
        fontFamily="Montserrat, sans-serif"
        fontWeight="900"
        fontSize="28"
        fill="#0d2b6b"
      >
        OBM
      </text>
    </svg>
  );
}

export function ObmTriangleLogo() {
  return (
    <svg viewBox="0 0 110 100" aria-hidden="true">
      <polygon points="55,8 96,74 14,74" fill="none" stroke="#1670c7" strokeWidth="6" strokeLinejoin="round" />
      <polygon points="55,28 79,68 31,68" fill="#0d2b6b" fillOpacity="0.16" />
      <path d="M55 8 L76 74 L55 58 Z" fill="#1b82d6" fillOpacity="0.85" />
      <path d="M55 8 L34 74 L55 58 Z" fill="#0d3c7a" fillOpacity="0.92" />
      <text
        x="55"
        y="92"
        textAnchor="middle"
        fontFamily="Montserrat, sans-serif"
        fontWeight="900"
        fontSize="22"
        fill="#0d2b6b"
      >
        OBM
      </text>
    </svg>
  );
}
