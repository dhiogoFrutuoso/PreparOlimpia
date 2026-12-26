import { Component, type ErrorInfo, type ReactNode } from "react";
import { LuArrowLeft, LuRefreshCw } from "react-icons/lu";

interface AppErrorBoundaryProps {
  children: ReactNode;
}

interface AppErrorBoundaryState {
  hasError: boolean;
}

export class AppErrorBoundary extends Component<
  AppErrorBoundaryProps,
  AppErrorBoundaryState
> {
  state: AppErrorBoundaryState = { hasError: false };

  static getDerivedStateFromError(): AppErrorBoundaryState {
    return { hasError: true };
  }

  componentDidCatch(_error: Error, _info: ErrorInfo): void {
    // Evita expor detalhes internos ou stack trace na interface pública.
  }

  private handleReload = () => {
    window.location.reload();
  };

  private handleGoHome = () => {
    this.setState({ hasError: false });
    window.location.assign("/");
  };

  render() {
    if (!this.state.hasError) {
      return this.props.children;
    }

    return (
      <div className="error-boundary-shell" role="alert">
        <div className="error-boundary-inner">
          <span className="system-code tabular-num" aria-hidden="true">
            500
          </span>
          <h1>Algo saiu do esperado ao abrir esta página.</h1>
          <p className="system-lead">
            Ocorreu um erro inesperado na tela. Seu checklist de preparação,
            rascunhos dissertativos e progresso salvos neste navegador não foram
            apagados.
          </p>
          <p className="error-boundary-hint">
            Tente recarregar a página. Se o problema continuar acontecendo ao
            repetir a mesma ação, volte ao início e avise pela página de{" "}
            <a href="/contato" className="legal-inline-link">
              Contato
            </a>
            .
          </p>
          <div className="hero-cta-row">
            <button
              type="button"
              className="btn-gold"
              onClick={this.handleReload}
            >
              <LuRefreshCw className="inline-icon" aria-hidden="true" />
              <span>Recarregar página</span>
            </button>
            <button
              type="button"
              className="btn-outline-light"
              onClick={this.handleGoHome}
            >
              <LuArrowLeft className="inline-icon" aria-hidden="true" />
              <span>Voltar ao início</span>
            </button>
          </div>
        </div>
      </div>
    );
  }
}
