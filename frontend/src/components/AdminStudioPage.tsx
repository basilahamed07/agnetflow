import { FormEvent, useState } from "react";
import type { Template, User } from "../lib/types";

interface AdminStudioPageProps {
  users: User[];
  templates: Template[];
  busy: boolean;
  onCreateBa: (payload: { email: string; full_name: string; password: string; role: "ba" }) => Promise<void>;
  onUpdateUser: (userId: number, payload: Partial<Pick<User, "full_name" | "is_active" | "role">>) => Promise<void>;
  onCreateTemplate: (payload: {
    name: string;
    description: string | null;
    body: string;
    is_default: boolean;
  }) => Promise<void>;
  onUpdateTemplate: (
    templateId: number,
    payload: Partial<{ name: string; description: string | null; body: string; is_default: boolean }>,
  ) => Promise<void>;
  onDeleteTemplate: (templateId: number) => Promise<void>;
}

const defaultTemplateBody = `{{ brd_content }}`;

export function AdminStudioPage({
  users,
  templates,
  busy,
  onCreateBa,
  onUpdateUser,
  onCreateTemplate,
  onUpdateTemplate,
  onDeleteTemplate,
}: AdminStudioPageProps) {
  const [userForm, setUserForm] = useState({
    email: "",
    full_name: "",
    password: "",
  });
  const [templateForm, setTemplateForm] = useState({
    name: "",
    description: "",
    body: defaultTemplateBody,
    is_default: false,
  });
  const [editingTemplateId, setEditingTemplateId] = useState<number | null>(null);

  async function handleUserSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    await onCreateBa({
      ...userForm,
      role: "ba",
    });
    setUserForm({ email: "", full_name: "", password: "" });
  }

  async function handleTemplateSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (editingTemplateId) {
      await onUpdateTemplate(editingTemplateId, {
        name: templateForm.name,
        description: templateForm.description || null,
        body: templateForm.body,
        is_default: templateForm.is_default,
      });
    } else {
      await onCreateTemplate({
        name: templateForm.name,
        description: templateForm.description || null,
        body: templateForm.body,
        is_default: templateForm.is_default,
      });
    }
    setEditingTemplateId(null);
    setTemplateForm({
      name: "",
      description: "",
      body: defaultTemplateBody,
      is_default: false,
    });
  }

  return (
    <div className="admin-grid">
      <section className="panel admin-block">
        <div className="card-head">
          <span className="eyebrow">BA Users</span>
          <h3>Create and control analyst access</h3>
        </div>

        <form className="stack" onSubmit={handleUserSubmit}>
          <label className="field">
            <span>Full name</span>
            <input
              value={userForm.full_name}
              onChange={(event) => setUserForm((current) => ({ ...current, full_name: event.target.value }))}
              required
            />
          </label>
          <label className="field">
            <span>Email</span>
            <input
              value={userForm.email}
              onChange={(event) => setUserForm((current) => ({ ...current, email: event.target.value }))}
              type="email"
              required
            />
          </label>
          <label className="field">
            <span>Password</span>
            <input
              value={userForm.password}
              onChange={(event) => setUserForm((current) => ({ ...current, password: event.target.value }))}
              type="password"
              required
            />
          </label>
          <button className="button primary wide" type="submit" disabled={busy}>
            Create BA account
          </button>
        </form>

        <div className="admin-list">
          {users
            .filter((user) => user.role === "ba")
            .map((user) => (
              <article key={user.id} className="admin-list-item">
                <div>
                  <strong>{user.full_name}</strong>
                  <p>{user.email}</p>
                </div>
                <button
                  className="button secondary"
                  type="button"
                  onClick={() => void onUpdateUser(user.id, { is_active: !user.is_active })}
                >
                  {user.is_active ? "Deactivate" : "Activate"}
                </button>
              </article>
            ))}
        </div>
      </section>

      <section className="panel admin-block">
        <div className="card-head">
          <span className="eyebrow">Template Studio</span>
          <h3>Curate the wrapper around the AI-generated BRD output</h3>
        </div>

        <div className="template-note">
          <strong>Supported variables</strong>
          <code>
            {`brd_content, submission, project, items, document_title, source_name, generated_on, executive_summary, source_excerpt, item.title, item.description, item.context, item.selected_order, item.identifier, item.acceptance_criteria`}
          </code>
        </div>

        <form className="stack" onSubmit={handleTemplateSubmit}>
          <label className="field">
            <span>Template name</span>
            <input
              value={templateForm.name}
              onChange={(event) => setTemplateForm((current) => ({ ...current, name: event.target.value }))}
              required
            />
          </label>
          <label className="field">
            <span>Description</span>
            <input
              value={templateForm.description}
              onChange={(event) => setTemplateForm((current) => ({ ...current, description: event.target.value }))}
            />
          </label>
          <label className="field">
            <span>Template body</span>
            <textarea
              value={templateForm.body}
              onChange={(event) => setTemplateForm((current) => ({ ...current, body: event.target.value }))}
              rows={10}
              required
            />
          </label>
          <label className="checkbox-row">
            <input
              checked={templateForm.is_default}
              onChange={(event) => setTemplateForm((current) => ({ ...current, is_default: event.target.checked }))}
              type="checkbox"
            />
            <span>Make this the default template</span>
          </label>
          <button className="button primary wide" type="submit" disabled={busy}>
            {editingTemplateId ? "Update template" : "Create template"}
          </button>
        </form>

        <div className="admin-list">
          {templates.map((template) => (
            <article key={template.id} className="admin-list-item template-list-item">
              <div>
                <strong>{template.name}</strong>
                <p>{template.description ?? "No description provided."}</p>
              </div>
              <div className="template-actions">
                <button
                  className="button secondary"
                  type="button"
                  onClick={() => {
                    setEditingTemplateId(template.id);
                    setTemplateForm({
                      name: template.name,
                      description: template.description ?? "",
                      body: template.body,
                      is_default: template.is_default,
                    });
                  }}
                >
                  Edit
                </button>
                <button className="button danger" type="button" onClick={() => void onDeleteTemplate(template.id)}>
                  Delete
                </button>
              </div>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
