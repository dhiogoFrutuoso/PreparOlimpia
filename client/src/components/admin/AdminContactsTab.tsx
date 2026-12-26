import { useCallback, useEffect, useState } from "react";
import { api } from "../../lib/api";
import type { ContactMessageItem, ContactStatus, ContactSubject } from "../../types";

interface AdminContactsTabProps {
  onDataChange: () => Promise<void> | void;
}

const SUBJECT_LABELS: Record<ContactSubject, string> = {
  duvida: "Dúvida",
  sugestao: "Sugestão",
  "erro-questao": "Erro em questão",
  "link-quebrado": "Link quebrado",
  takedown: "Takedown / direitos",
  "privacidade-lgpd": "Privacidade / LGPD",
  outro: "Outro",
};

const STATUS_LABELS: Record<ContactStatus, string> = {
  new: "Nova",
  in_review: "Em análise",
  resolved: "Resolvida",
  reviewed: "Resolvida",
};

export function AdminContactsTab({ onDataChange }: AdminContactsTabProps) {
  const [items, setItems] = useState<ContactMessageItem[]>([]);
  const [statusFilter, setStatusFilter] = useState("");
  const [subjectFilter, setSubjectFilter] = useState("");
  const [loading, setLoading] = useState(true);
  const [feedback, setFeedback] = useState("");
  const [isError, setIsError] = useState(false);

  const loadContacts = useCallback(async () => {
    setLoading(true);
    try {
      const params: Record<string, string> = { limit: "100" };
      if (statusFilter) params.status = statusFilter;
      if (subjectFilter) params.subject = subjectFilter;
      const res = await api.adminListContacts(params);
      setItems(res.items);
    } catch (err) {
      setIsError(true);
      setFeedback(
        err instanceof Error ? err.message : "Erro ao carregar mensagens."
      );
    } finally {
      setLoading(false);
    }
  }, [statusFilter, subjectFilter]);

  useEffect(() => {
    void loadContacts();
  }, [loadContacts]);

  async function handleStatusChange(id: string, nextStatus: ContactStatus) {
    setFeedback("");
    setIsError(false);
    try {
      await api.adminUpdateContact(id, { status: nextStatus });
      setFeedback("Status da mensagem atualizado.");
      await loadContacts();
      await onDataChange();
    } catch (err) {
      setIsError(true);
      setFeedback(err instanceof Error ? err.message : "Erro ao atualizar status.");
    }
  }

  return (
    <div className="admin-section">
      <div className="admin-toolbar">
        <div className="admin-filters-inline">
          <div className="form-field">
            <label htmlFor="admin-c-status">Status</label>
            <select
              id="admin-c-status"
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
            >
              <option value="">Todos</option>
              <option value="new">Novas</option>
              <option value="in_review">Em análise</option>
              <option value="resolved">Resolvidas</option>
            </select>
          </div>

          <div className="form-field">
            <label htmlFor="admin-c-subject">Assunto</label>
            <select
              id="admin-c-subject"
              value={subjectFilter}
              onChange={(e) => setSubjectFilter(e.target.value)}
            >
              <option value="">Todos</option>
              {Object.entries(SUBJECT_LABELS).map(([value, label]) => (
                <option key={value} value={value}>
                  {label}
                </option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {feedback && (
        <p className={`profile-feedback ${isError ? "is-error" : "is-ok"}`} role="status">
          {feedback}
        </p>
      )}

      {loading ? (
        <div className="state-band">
          <p>Carregando mensagens...</p>
        </div>
      ) : items.length === 0 ? (
        <div className="state-band">
          <p>Nenhuma mensagem encontrada para esses filtros.</p>
        </div>
      ) : (
        <div className="admin-list">
          {items.map((msg) => {
            const normalizedStatus =
              msg.status === "reviewed" ? "resolved" : msg.status;
            const dateLabel = new Intl.DateTimeFormat("pt-BR", {
              day: "2-digit",
              month: "2-digit",
              year: "numeric",
            }).format(new Date(msg.createdAt));

            return (
              <article key={msg._id} className="admin-contact-row">
                <div className="admin-contact-head">
                  <div>
                    <div className="admin-row-meta">
                      <span className="admin-row-badge">
                        {SUBJECT_LABELS[msg.subject] || msg.subject}
                      </span>
                      <span>{dateLabel}</span>
                      <span
                        className={`admin-status-tag is-contact-${normalizedStatus}`}
                      >
                        {STATUS_LABELS[msg.status] || msg.status}
                      </span>
                    </div>
                    <h3>
                      {msg.name}{" "}
                      <span className="admin-contact-email">&lt;{msg.email}&gt;</span>
                    </h3>
                  </div>

                  <div className="form-field admin-contact-status-select">
                    <label htmlFor={`status-${msg._id}`} className="sr-only">
                      Atualizar status de {msg.name}
                    </label>
                    <select
                      id={`status-${msg._id}`}
                      value={normalizedStatus}
                      onChange={(e) => {
                        void handleStatusChange(
                          msg._id,
                          e.target.value as ContactStatus
                        );
                      }}
                    >
                      <option value="new">Nova</option>
                      <option value="in_review">Em análise</option>
                      <option value="resolved">Resolvida</option>
                    </select>
                  </div>
                </div>

                <p className="admin-contact-body">{msg.message}</p>
              </article>
            );
          })}
        </div>
      )}
    </div>
  );
}
