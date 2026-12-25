export function ComingSoonBadge({
  label = "Em breve",
  compact = false,
}: {
  label?: string;
  compact?: boolean;
}) {
  return (
    <span className={`coming-soon-badge${compact ? " compact" : ""}`}>
      <span className="soon-dot" aria-hidden="true" />
      <span>{label}</span>
    </span>
  );
}
