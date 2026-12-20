export function BrandLogo({ small = false }: { small?: boolean }) {
  return (
    <svg
      viewBox="0 0 360 92"
      className={small ? "logo-svg small" : "logo-svg"}
      role="img"
      aria-label="PreparOlímpia"
    >
      <path
        d="M 88 22 Q 180 2 272 22"
        fill="none"
        stroke="#f7b718"
        strokeWidth="4.5"
        strokeLinecap="round"
      />
      <path
        d="M 72 68 Q 180 94 288 68"
        fill="none"
        stroke="#f7b718"
        strokeWidth="5"
        strokeLinecap="round"
      />
      <text
        x="58"
        y="59"
        fontFamily="Georgia, serif"
        fontWeight="900"
        fontSize="42"
        fill="#102c6c"
      >
        P
      </text>
      <g transform="translate(86, 28)">
        <path
          d="M 2 7 Q 16 1 32 4"
          fill="none"
          stroke="#f7b718"
          strokeWidth="5.5"
          strokeLinecap="round"
        />
        <path
          d="M 10 5 Q 8 20 5 30"
          fill="none"
          stroke="#f7b718"
          strokeWidth="5.5"
          strokeLinecap="round"
        />
        <path
          d="M 22 5 Q 20 19 23 28 Q 25 31 29 29"
          fill="none"
          stroke="#f7b718"
          strokeWidth="5.5"
          strokeLinecap="round"
        />
      </g>
      <text
        x="115"
        y="59"
        fontFamily="Plus Jakarta Sans, sans-serif"
        fontWeight="800"
        fontSize="36"
        fill="#102c6c"
        letterSpacing="-1"
      >
        epar
      </text>
      <g transform="translate(194, 24)">
        <circle
          cx="19"
          cy="19"
          r="17.5"
          fill="#ffffff"
          fillOpacity="0.92"
          stroke="#d5deed"
          strokeWidth="1.5"
        />
        <circle cx="13" cy="15" r="5.5" fill="none" stroke="#1d65c1" strokeWidth="2.1" />
        <circle cx="24" cy="15" r="5.5" fill="none" stroke="#e23b2f" strokeWidth="2.1" />
        <circle cx="18.5" cy="21" r="5.5" fill="none" stroke="#f4b400" strokeWidth="2.1" />
        <circle cx="11" cy="22" r="4.8" fill="none" stroke="#1f2937" strokeWidth="1.9" />
        <circle cx="26" cy="22" r="4.8" fill="none" stroke="#1a9c4a" strokeWidth="1.9" />
      </g>
      <text
        x="234"
        y="59"
        fontFamily="Plus Jakarta Sans, sans-serif"
        fontWeight="800"
        fontSize="36"
        fill="#102c6c"
        letterSpacing="-1"
      >
        límpia
      </text>
    </svg>
  );
}
