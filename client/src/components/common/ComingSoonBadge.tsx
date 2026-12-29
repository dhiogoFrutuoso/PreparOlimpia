export function ComingSoonBadge({
  label = "Em breve",
  compact = false,
}: {
  label?: string;
  compact?: boolean;
}) {
  return (
    <span className={`coming-soon-badge${compact ? " compact" : ""}`}>
      ({label.toLowerCase()})
    </span>
  );
}
