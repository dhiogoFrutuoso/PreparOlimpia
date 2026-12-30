import { LuChevronDown } from "react-icons/lu";

export interface LoadMoreFooterProps {
  shownCount: number;
  totalCount: number;
  itemLabelSingular: string;
  itemLabelPlural: string;
  step?: number;
  loading?: boolean;
  onLoadMore: () => void;
}

export function LoadMoreFooter({
  shownCount,
  totalCount,
  itemLabelSingular,
  itemLabelPlural,
  step = 10,
  loading = false,
  onLoadMore,
}: LoadMoreFooterProps) {
  const remaining = Math.max(0, totalCount - shownCount);
  if (remaining <= 0) return null;

  const nextBatch = Math.min(step, remaining);
  const label = totalCount === 1 ? itemLabelSingular : itemLabelPlural;

  return (
    <div className="load-more-footer" data-testid="load-more-footer">
      <p className="load-more-status tabular-num">
        Mostrando {shownCount.toLocaleString("pt-BR")} de{" "}
        {totalCount.toLocaleString("pt-BR")} {label}
      </p>
      <button
        type="button"
        className="btn-load-more"
        disabled={loading}
        onClick={onLoadMore}
      >
        <span>
          {loading ? "Carregando..." : `Ver mais (+${nextBatch})`}
        </span>
        {!loading && <LuChevronDown className="inline-icon" aria-hidden="true" />}
      </button>
    </div>
  );
}
