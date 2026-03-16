import { FormEvent, useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import type { MessageBubble, Submission } from "../lib/types";
import { formatDateTime } from "../lib/utils";

interface BaIntakePageProps {
  latestSubmission: Submission | null;
  onCreateEmailSubmission: (payload: { emailText: string; emailSubject?: string | null }) => Promise<void>;
  onCreateFileSubmission: (payload: { file: File; emailSubject?: string | null }) => Promise<void>;
  busy: boolean;
  notice: string | null;
  draftMessages: MessageBubble[];
}

const prompts = [
  "Paste a client email and let AI pull out the strongest requirement titles.",
  "Upload a BRD, proposal, or meeting note to extract candidate summary items.",
  "Create a polished docx by curating only the five items that matter most.",
];

export function BaIntakePage({
  latestSubmission,
  onCreateEmailSubmission,
  onCreateFileSubmission,
  busy,
  notice,
  draftMessages,
}: BaIntakePageProps) {
  const [emailSubject, setEmailSubject] = useState("");
  const [emailText, setEmailText] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const navigate = useNavigate();

  useEffect(() => {
    if (!latestSubmission || latestSubmission.status !== "completed") return;
    setEmailText("");
    setFile(null);
  }, [latestSubmission]);

  async function handleEmailSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    await onCreateEmailSubmission({
      emailText,
      emailSubject: emailSubject || null,
    });
  }

  async function handleFileSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!file) return;
    await onCreateFileSubmission({
      file,
      emailSubject: emailSubject || null,
    });
  }

  return (
    <div className="ba-grid ba-grid-intake">
      <section className="chat-stage panel">
        <div className="chat-stage-header">
          <span className="eyebrow">Chat Intake</span>
          <h3>Feed the workspace like a conversation, not a form.</h3>
          <p>
            Upload a document or paste raw email text. The backend extracts candidate titles and
            descriptions plus context, then you move straight into curation and detailed BRD generation.
          </p>
        </div>

        <div className="prompt-ribbon">
          {prompts.map((prompt) => (
            <button
              key={prompt}
              className="prompt-pill"
              type="button"
              onClick={() => setEmailText(prompt)}
            >
              {prompt}
            </button>
          ))}
        </div>

        <div className="chat-thread">
          {draftMessages.map((message) => (
            <article key={message.id} className={`bubble ${message.role} ${message.tone ?? "default"}`}>
              {message.title ? <strong>{message.title}</strong> : null}
              <p>{message.body}</p>
            </article>
          ))}

          {latestSubmission ? (
            <article className="bubble assistant success">
              <strong>Latest extraction complete</strong>
              <p>
                Submission #{latestSubmission.id} finished with {latestSubmission.extracted_count} extracted
                items. Created {formatDateTime(latestSubmission.created_at)}.
              </p>
              <button
                className="button primary"
                type="button"
                onClick={() => navigate("/ba/studio")}
              >
                Open Selection Studio
              </button>
            </article>
          ) : null}
        </div>

        {notice ? <div className="inline-alert info">{notice}</div> : null}
      </section>

      <section className="intake-stack">
        <form className="panel intake-card" onSubmit={handleEmailSubmit}>
          <div className="card-head">
            <span className="eyebrow">Email Text</span>
            <h3>Paste an email thread or plain-text brief</h3>
          </div>

          <label className="field">
            <span>Email subject</span>
            <input
              value={emailSubject}
              onChange={(event) => setEmailSubject(event.target.value)}
              placeholder="Optional subject line"
            />
          </label>

          <label className="field">
            <span>Email body</span>
            <textarea
              value={emailText}
              onChange={(event) => setEmailText(event.target.value)}
              placeholder="Paste the email or rough business notes here..."
              rows={10}
            />
          </label>

          <button className="button primary wide" type="submit" disabled={busy || !emailText.trim()}>
            {busy ? "Extracting..." : "Extract from email text"}
          </button>
        </form>

        <form className="panel intake-card" onSubmit={handleFileSubmit}>
          <div className="card-head">
            <span className="eyebrow">Document Upload</span>
            <h3>Drop in a document and turn it into selectable items</h3>
          </div>

          <label className="dropzone">
            <input
              type="file"
              onChange={(event) => setFile(event.target.files?.[0] ?? null)}
              hidden
            />
            <span>{file ? file.name : "Choose a PDF, DOCX, XLSX, TXT, MD, or EML file"}</span>
            <small>Supported by the backend extraction service.</small>
          </label>

          <button className="button secondary wide" type="submit" disabled={busy || !file}>
            {busy ? "Uploading..." : "Upload and extract"}
          </button>
        </form>
      </section>
    </div>
  );
}
