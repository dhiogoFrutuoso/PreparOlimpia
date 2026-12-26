import { useEffect, useState } from "react";
import { LuWifi, LuWifiOff } from "react-icons/lu";

export function OfflineBanner() {
  const [isOnline, setIsOnline] = useState<boolean>(() =>
    typeof navigator === "undefined" ? true : navigator.onLine
  );
  const [justReconnected, setJustReconnected] = useState(false);

  useEffect(() => {
    let timer: number | undefined;

    const handleOffline = () => {
      if (timer !== undefined) {
        window.clearTimeout(timer);
        timer = undefined;
      }
      setJustReconnected(false);
      setIsOnline(false);
    };

    const handleOnline = () => {
      setIsOnline(true);
      setJustReconnected(true);
      timer = window.setTimeout(() => {
        setJustReconnected(false);
      }, 4000);
    };

    window.addEventListener("offline", handleOffline);
    window.addEventListener("online", handleOnline);

    return () => {
      window.removeEventListener("offline", handleOffline);
      window.removeEventListener("online", handleOnline);
      if (timer !== undefined) {
        window.clearTimeout(timer);
      }
    };
  }, []);

  if (isOnline && !justReconnected) {
    return null;
  }

  return (
    <div
      className={`offline-banner${isOnline ? " is-restored" : ""}`}
      role="status"
      aria-live="polite"
    >
      {isOnline ? (
        <>
          <LuWifi className="offline-banner-icon" aria-hidden="true" />
          <p>Conexão restabelecida. Os recursos do servidor já estão disponíveis novamente.</p>
        </>
      ) : (
        <>
          <LuWifiOff className="offline-banner-icon" aria-hidden="true" />
          <p>
            <strong>Sem conexão com a internet.</strong> Seu checklist, progresso
            salvo e rascunhos locais continuam disponíveis neste navegador.
          </p>
        </>
      )}
    </div>
  );
}
