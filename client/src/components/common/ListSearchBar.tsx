import { LuSearch, LuX } from "react-icons/lu";

export interface ListSearchBarProps {
  id: string;
  label?: string;
  placeholder: string;
  value: string;
  onChange: (nextValue: string) => void;
  ariaLabel?: string;
}

export function ListSearchBar({
  id,
  label = "Pesquisar",
  placeholder,
  value,
  onChange,
  ariaLabel,
}: ListSearchBarProps) {
  return (
    <div
      className="list-search-bar"
      role="search"
      aria-label={ariaLabel || label}
    >
      <label htmlFor={id} className="list-search-label">
        {label}
      </label>
      <div className="list-search-input-wrap">
        <LuSearch className="list-search-icon" aria-hidden="true" />
        <input
          id={id}
          type="search"
          className="list-search-input"
          value={value}
          onChange={(e) => onChange(e.target.value)}
          placeholder={placeholder}
          autoComplete="off"
          spellCheck={false}
        />
        {value.length > 0 && (
          <button
            type="button"
            className="list-search-clear"
            onClick={() => onChange("")}
            aria-label="Limpar pesquisa"
            title="Limpar pesquisa"
          >
            <LuX aria-hidden="true" />
          </button>
        )}
      </div>
    </div>
  );
}
