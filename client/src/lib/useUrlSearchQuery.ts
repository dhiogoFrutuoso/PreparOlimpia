import { useCallback, useEffect, useRef, useState } from "react";
import type { SetURLSearchParams } from "react-router-dom";

/**
 * Sincroniza uma barra de pesquisa controlada com o parâmetro `?q=` da URL
 * sem condições de corrida ao limpar filtros ou navegar pelo histórico.
 */
export function useUrlSearchQuery(
  searchParams: URLSearchParams,
  setSearchParams: SetURLSearchParams,
  paramName = "q",
  delayMs = 180
) {
  const urlQuery = (searchParams.get(paramName) || "").trim();
  const [inputValue, setInputValue] = useState(urlQuery);
  const lastCommittedRef = useRef(urlQuery);
  const timerRef = useRef<number | null>(null);

  useEffect(() => {
    if (urlQuery !== lastCommittedRef.current) {
      if (timerRef.current !== null) {
        window.clearTimeout(timerRef.current);
        timerRef.current = null;
      }
      lastCommittedRef.current = urlQuery;
      setInputValue(urlQuery);
    }
  }, [urlQuery]);

  useEffect(() => {
    return () => {
      if (timerRef.current !== null) {
        window.clearTimeout(timerRef.current);
      }
    };
  }, []);

  const commitQuery = useCallback(
    (trimmed: string) => {
      lastCommittedRef.current = trimmed;
      setSearchParams(
        (prev) => {
          const current = (prev.get(paramName) || "").trim();
          if (current === trimmed) return prev;
          const next = new URLSearchParams(prev);
          if (trimmed) {
            next.set(paramName, trimmed);
          } else {
            next.delete(paramName);
          }
          next.delete("page");
          return next;
        },
        { replace: true }
      );
    },
    [paramName, setSearchParams]
  );

  const onInputChange = useCallback(
    (nextRaw: string) => {
      setInputValue(nextRaw);
      if (timerRef.current !== null) {
        window.clearTimeout(timerRef.current);
        timerRef.current = null;
      }
      const trimmed = nextRaw.trim();
      if (trimmed === "") {
        commitQuery("");
        return;
      }
      timerRef.current = window.setTimeout(() => {
        timerRef.current = null;
        commitQuery(trimmed);
      }, delayMs);
    },
    [commitQuery, delayMs]
  );

  const resetSearch = useCallback(() => {
    if (timerRef.current !== null) {
      window.clearTimeout(timerRef.current);
      timerRef.current = null;
    }
    lastCommittedRef.current = "";
    setInputValue("");
  }, []);

  return {
    query: urlQuery,
    inputValue,
    onInputChange,
    resetSearch,
  };
}
