import { useDeferredValue, useState } from "react";
import type { ExtractedItem, GeneratedDocument, Submission, Template } from "../lib/types";
import { formatDateTime } from "../lib/utils";

interface BaStudioPageProps {
  submissions: Submission[];
  activeSubmission: Submission | null;
  extractedItems: ExtractedItem[];
  templates: Template[];
  selectedItemIds: number[];
  recentDocuments: GeneratedDocument[];
  busySelection: boolean;
  busyGeneration: boolean;
  onSelectSubmission: (submissionId: number) => Promise<void>;
  onSelectionChange: (itemIds: number[]) => Promise<void>;
  onGenerate: (templateId: number) => Promise<void>;
  onDownload: (generatedDocumentId: number) => Promise<void>;
}

export function BaStudioPage({
  submissions,
  activeSubmission,
  extractedItems,
  templates,
  selectedItemIds,
  recentDocuments,
  busySelection,
  busyGeneration,
  onSelectSubmission,
  onSelectionChange,
  onGenerate,
  onDownload,
}: BaStudioPageProps) {
  const [activeTemplateId, setActiveTemplateId] = useState<number | null>(templates.find((item) => item.is_default)?.id ?? null);
  const [query, setQuery] = useState("");
  const deferredQuery = useDeferredValue(query);

  const visibleItems = extractedItems.filter((item) => {
    const haystack = `${item.title} ${item.description} ${item.context ?? ""}`.toLowerCase();
    return haystack.includes(deferredQuery.toLowerCase());
  });

  async function toggleItem(itemId: number) {
    const exists = selectedItemIds.includes(itemId);
    const nextIds = exists
      ? selectedItemIds.filter((id) => id !== itemId)
      : [...selectedItemIds, itemId];
    if (!exists && selectedItemIds.length >= 5) return;
    await onSelectionChange(nextIds);
  }

  return (
    <div className="ba-grid ba-grid-studio">
      <section className="panel studio-column">
        <div className="card-head">
          <span className="eyebrow">Selection Studio</span>
          <h3>Curate detailed requirement candidates before BRD generation</h3>
        </div>

        <div className="submission-rail">
          {submissions.map((submission) => (
            <button
              key={submission.id}
              className={`submission-chip ${activeSubmission?.id === submission.id ? "active" : ""}`}
              type="button"
              onClick={() => onSelectSubmission(submission.id)}
            >
              <strong>Submission #{submission.id}</strong>
              <span>{submission.original_filename ?? submission.email_subject ?? submission.source_type}</span>
            </button>
          ))}
        </div>

        <label className="field">
          <span>Search extracted items</span>
          <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Filter by title, description, or context" />
        </label>

        <div className="selection-status">
          <strong>{selectedItemIds.length} / 5 selected</strong>
          <span>{busySelection ? "Saving your selection..." : "Select up to five items in your preferred order."}</span>
        </div>

        <div className="extracted-grid">
          {visibleItems.map((item) => {
            const selectedIndex = selectedItemIds.indexOf(item.id);
            const selected = selectedIndex >= 0;
            return (
              <button
                key={item.id}
                type="button"
                className={`extracted-card ${selected ? "selected" : ""}`}
                onClick={() => void toggleItem(item.id)}
              >
                <div className="extracted-card-head">
                  <span className="confidence-pill">
                    {item.ai_confidence ? `${Math.round(item.ai_confidence * 100)}%` : "AI"}
                  </span>
                  {selected ? <span className="order-badge">{selectedIndex + 1}</span> : null}
                </div>
                <strong>{item.title}</strong>
                <div className="extracted-card-copy">
                  <span className="mini-label">Description</span>
                  <p>{item.description}</p>
                </div>
                <div className="extracted-card-copy context">
                  <span className="mini-label">Context</span>
                  <p>{item.context ?? "No extra context returned for this item."}</p>
                </div>
              </button>
            );
          })}
        </div>
      </section>

      <section className="studio-side">
        <div className="panel template-panel">
          <div className="card-head">
            <span className="eyebrow">BRD Composer</span>
            <h3>Send the selected requirement set into a detailed BRD draft</h3>
            <p>
              The selected items, their descriptions, and their contexts are sent to the BRD
              generation step to produce a fuller business document.
            </p>
          </div>

          <div className="template-stack">
            {templates.map((template) => (
              <button
                key={template.id}
                className={`template-tile ${activeTemplateId === template.id ? "active" : ""}`}
                type="button"
                onClick={() => setActiveTemplateId(template.id)}
              >
                <div>
                  <strong>{template.name}</strong>
                  <p>{template.description ?? "No description provided."}</p>
                </div>
                {template.is_default ? <span className="template-badge">Default</span> : null}
              </button>
            ))}
          </div>

          <button
            className="button primary wide"
            type="button"
            disabled={!activeSubmission || !activeTemplateId || !selectedItemIds.length || busyGeneration}
            onClick={() => activeTemplateId && void onGenerate(activeTemplateId)}
          >
            {busyGeneration ? "Generating detailed BRD..." : "Generate detailed BRD"}
          </button>
        </div>

        <div className="panel recent-panel">
          <div className="card-head">
            <span className="eyebrow">Recent Output</span>
            <h3>Download the latest generated documents</h3>
          </div>

          <div className="recent-list">
            {recentDocuments.length ? (
              recentDocuments.map((document) => (
                <article key={document.id} className="recent-item">
                  <div>
                    <strong>Generated #{document.id}</strong>
                    <p>{formatDateTime(document.created_at)}</p>
                  </div>
                  <button className="button secondary" type="button" onClick={() => void onDownload(document.id)}>
                    Download
                  </button>
                </article>
              ))
            ) : (
              <div className="empty-state">No generated files yet. Pick items and generate your first DOCX.</div>
            )}
          </div>
        </div>
      </section>
    </div>
  );
}
