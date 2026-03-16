import { startTransition, useEffect, useState } from "react";
import { Navigate, Route, Routes, useLocation, useNavigate } from "react-router-dom";
import type { ReactElement } from "react";
import { AdminStudioPage } from "./components/AdminStudioPage";
import { BaIntakePage } from "./components/BaIntakePage";
import { BaStudioPage } from "./components/BaStudioPage";
import { LoginPage } from "./components/LoginPage";
import { WorkspaceShell } from "./components/WorkspaceShell";
import { usePersistentState } from "./hooks/usePersistentState";
import { api } from "./lib/api";
import type {
  ExtractedItem,
  GeneratedDocument,
  MessageBubble,
  Submission,
  SubmissionDetail,
  Template,
  User,
} from "./lib/types";

export default function App() {
  const [token, setToken] = usePersistentState<string | null>("reqflow-token", null);
  const [user, setUser] = useState<User | null>(null);
  const [authBusy, setAuthBusy] = useState(false);
  const [appBusy, setAppBusy] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [users, setUsers] = useState<User[]>([]);
  const [templates, setTemplates] = useState<Template[]>([]);
  const [submissions, setSubmissions] = useState<Submission[]>([]);
  const [activeSubmission, setActiveSubmission] = useState<SubmissionDetail | null>(null);
  const [recentDocuments, setRecentDocuments] = usePersistentState<GeneratedDocument[]>("reqflow-docs", []);
  const [busySelection, setBusySelection] = useState(false);
  const [busyGeneration, setBusyGeneration] = useState(false);
  const [notice, setNotice] = useState<string | null>(null);
  const [draftMessages, setDraftMessages] = useState<MessageBubble[]>([
    {
      id: "system-welcome",
      role: "assistant",
      title: "Welcome to Chat Intake",
      body: "Start with a document or raw email text. The system will extract candidate titles and descriptions for you to curate.",
      tone: "default",
    },
  ]);

  const navigate = useNavigate();
  const location = useLocation();

  useEffect(() => {
    if (!token) {
      setAppBusy(false);
      setUser(null);
      return;
    }

    let cancelled = false;
    setAppBusy(true);

    void (async () => {
      try {
        const currentUser = await api.getCurrentUser(token);
        if (cancelled) return;
        setUser(currentUser);
        await refreshWorkspace(token, currentUser.role);
        routeByRole(currentUser.role, location.pathname, navigate);
      } catch (requestError) {
        if (!cancelled) {
          clearSession();
          setError(requestError instanceof Error ? requestError.message : "Unable to restore session.");
        }
      } finally {
        if (!cancelled) setAppBusy(false);
      }
    })();

    return () => {
      cancelled = true;
    };
  }, [token]);

  useEffect(() => {
    if (!notice) return;
    const timer = window.setTimeout(() => setNotice(null), 5000);
    return () => window.clearTimeout(timer);
  }, [notice]);

  async function refreshWorkspace(sessionToken: string, role: User["role"]) {
    const sharedTemplatesPromise = api.listTemplates(sessionToken);

    if (role === "admin") {
      const [userList, templateList] = await Promise.all([
        api.listUsers(sessionToken),
        sharedTemplatesPromise,
      ]);
      startTransition(() => {
        setUsers(userList);
        setTemplates(templateList);
      });
      return;
    }

    const [submissionList, templateList] = await Promise.all([
      api.listSubmissions(sessionToken),
      sharedTemplatesPromise,
    ]);

    let submissionDetail: SubmissionDetail | null = null;
    const prioritizedSubmission = submissionList[0];
    if (prioritizedSubmission) {
      try {
        submissionDetail = await api.getSubmission(sessionToken, prioritizedSubmission.id);
      } catch {
        submissionDetail = null;
      }
    }

    startTransition(() => {
      setSubmissions(submissionList);
      setTemplates(templateList);
      setActiveSubmission(submissionDetail);
    });
  }

  function clearSession() {
    setToken(null);
    setUser(null);
    setUsers([]);
    setTemplates([]);
    setSubmissions([]);
    setActiveSubmission(null);
    setError(null);
    navigate("/login");
  }

  async function handleLogin(email: string, password: string) {
    setAuthBusy(true);
    setError(null);
    try {
      const response = await api.login(email, password);
      setToken(response.access_token);
      setNotice("Session opened successfully.");
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Login failed.");
    } finally {
      setAuthBusy(false);
    }
  }

  async function handleCreateEmailSubmission(payload: { emailText: string; emailSubject?: string | null }) {
    if (!token) return;
    setBusySelection(true);
    setError(null);
    try {
      setDraftMessages((current) => [
        ...current,
        {
          id: `user-${Date.now()}`,
          role: "user",
          body: payload.emailText,
        },
      ]);
      const submission = await api.createSubmission(token, payload);
      const detail = await api.getSubmission(token, submission.id);
      const submissionList = await api.listSubmissions(token);
      startTransition(() => {
        setSubmissions(submissionList);
        setActiveSubmission(detail);
        setDraftMessages((current) => [
          ...current,
          {
            id: `assistant-${Date.now()}`,
            role: "assistant",
            title: `Extraction ready for submission #${submission.id}`,
            body: `I found ${submission.extracted_count} candidate items. Move to Selection Studio to curate up to five.`,
            tone: "success",
          },
        ]);
      });
      setNotice("Extraction completed. Your items are ready in Selection Studio.");
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Failed to submit email text.");
    } finally {
      setBusySelection(false);
    }
  }

  async function handleCreateFileSubmission(payload: { file: File; emailSubject?: string | null }) {
    if (!token) return;
    setBusySelection(true);
    setError(null);
    try {
      setDraftMessages((current) => [
        ...current,
        {
          id: `file-${Date.now()}`,
          role: "user",
          title: "Uploaded document",
          body: payload.file.name,
        },
      ]);
      const submission = await api.createSubmission(token, payload);
      const detail = await api.getSubmission(token, submission.id);
      const submissionList = await api.listSubmissions(token);
      startTransition(() => {
        setSubmissions(submissionList);
        setActiveSubmission(detail);
      });
      setNotice("Document extracted successfully.");
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Failed to upload document.");
    } finally {
      setBusySelection(false);
    }
  }

  async function handleSelectSubmission(submissionId: number) {
    if (!token) return;
    const detail = await api.getSubmission(token, submissionId);
    setActiveSubmission(detail);
  }

  async function handleSelectionChange(itemIds: number[]) {
    if (!token || !activeSubmission) return;
    setBusySelection(true);
    try {
      const updatedItems = await api.selectItems(token, activeSubmission.id, itemIds);
      setActiveSubmission((current) =>
        current
          ? {
              ...current,
              extracted_items: updatedItems,
            }
          : current,
      );
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Failed to save selection.");
    } finally {
      setBusySelection(false);
    }
  }

  async function handleGenerate(templateId: number) {
    if (!token || !activeSubmission) return;
    const selectedIds = activeSubmission.extracted_items
      .filter((item) => item.is_selected)
      .sort((left, right) => (left.selected_order ?? 999) - (right.selected_order ?? 999))
      .map((item) => item.id);

    setBusyGeneration(true);
    try {
      const generated = await api.createGeneratedDocument(token, {
        submission_id: activeSubmission.id,
        template_id: templateId,
        selected_item_ids: selectedIds,
      });
      setRecentDocuments((current) => [generated, ...current.filter((item) => item.id !== generated.id)].slice(0, 8));
      setNotice("DOCX generated successfully.");
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Failed to generate document.");
    } finally {
      setBusyGeneration(false);
    }
  }

  async function handleDownload(documentId: number) {
    if (!token) return;
    try {
      const blob = await api.downloadGeneratedDocument(token, documentId);
      const url = window.URL.createObjectURL(blob);
      const anchor = document.createElement("a");
      anchor.href = url;
      anchor.download = `generated-${documentId}.docx`;
      anchor.click();
      window.URL.revokeObjectURL(url);
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Download failed.");
    }
  }

  async function handleCreateBa(payload: { email: string; full_name: string; password: string; role: "ba" }) {
    if (!token) return;
    try {
      await api.registerBa(token, payload);
      const userList = await api.listUsers(token);
      setUsers(userList);
      setNotice("BA account created.");
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Failed to create BA.");
    }
  }

  async function handleUpdateUser(
    userId: number,
    payload: Partial<Pick<User, "full_name" | "is_active" | "role">>,
  ) {
    if (!token) return;
    try {
      await api.updateUser(token, userId, payload);
      const userList = await api.listUsers(token);
      setUsers(userList);
      setNotice("User updated.");
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Failed to update user.");
    }
  }

  async function handleCreateTemplate(payload: {
    name: string;
    description: string | null;
    body: string;
    is_default: boolean;
  }) {
    if (!token) return;
    try {
      await api.createTemplate(token, payload);
      const templateList = await api.listTemplates(token);
      setTemplates(templateList);
      setNotice("Template created.");
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Failed to create template.");
    }
  }

  async function handleUpdateTemplate(
    templateId: number,
    payload: Partial<{ name: string; description: string | null; body: string; is_default: boolean }>,
  ) {
    if (!token) return;
    try {
      await api.updateTemplate(token, templateId, payload);
      const templateList = await api.listTemplates(token);
      setTemplates(templateList);
      setNotice("Template updated.");
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Failed to update template.");
    }
  }

  async function handleDeleteTemplate(templateId: number) {
    if (!token) return;
    try {
      await api.deleteTemplate(token, templateId);
      const templateList = await api.listTemplates(token);
      setTemplates(templateList);
      setNotice("Template deleted.");
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Failed to delete template.");
    }
  }

  if (appBusy) {
    return (
      <div className="loading-screen">
        <div className="loading-card panel">
          <span className="eyebrow">ReqFlow</span>
          <h1>Loading workspace</h1>
          <p>Calibrating the intake and selection surfaces.</p>
        </div>
      </div>
    );
  }

  const baSelectedIds = activeSubmission?.extracted_items
    .filter((item) => item.is_selected)
    .sort((left, right) => (left.selected_order ?? 999) - (right.selected_order ?? 999))
    .map((item) => item.id) ?? [];

  return (
    <>
      {error ? <div className="floating-notice danger">{error}</div> : null}
      {notice ? <div className="floating-notice success">{notice}</div> : null}

      <Routes>
        <Route
          path="/login"
          element={
            token && user ? (
              <Navigate to={user.role === "admin" ? "/admin" : "/ba/intake"} replace />
            ) : (
              <LoginPage onLogin={handleLogin} busy={authBusy} error={error} />
            )
          }
        />

        <Route
          path="/ba/intake"
          element={
            <Protected role="ba" user={user}>
              <WorkspaceShell
                user={user!}
                title="BA Workspace"
                subtitle="Converse with the intake engine, then move into a tactile curation surface."
                navItems={[
                  { to: "/ba/intake", label: "Chat Intake" },
                  { to: "/ba/studio", label: "Selection Studio" },
                ]}
                actions={<span className="topline-stat">{submissions.length} submissions</span>}
                onLogout={clearSession}
              >
                <BaIntakePage
                  latestSubmission={submissions[0] ?? null}
                  onCreateEmailSubmission={handleCreateEmailSubmission}
                  onCreateFileSubmission={handleCreateFileSubmission}
                  busy={busySelection}
                  notice={notice}
                  draftMessages={draftMessages}
                />
              </WorkspaceShell>
            </Protected>
          }
        />

        <Route
          path="/ba/studio"
          element={
            <Protected role="ba" user={user}>
              <WorkspaceShell
                user={user!}
                title="Selection Studio"
                subtitle="Choose only the strongest extracted signals, pair them with a template, and output a polished DOCX."
                navItems={[
                  { to: "/ba/intake", label: "Chat Intake" },
                  { to: "/ba/studio", label: "Selection Studio" },
                ]}
                actions={<span className="topline-stat">{baSelectedIds.length} selected</span>}
                onLogout={clearSession}
              >
                <BaStudioPage
                  submissions={submissions}
                  activeSubmission={activeSubmission}
                  extractedItems={activeSubmission?.extracted_items ?? []}
                  templates={templates}
                  selectedItemIds={baSelectedIds}
                  recentDocuments={recentDocuments}
                  busySelection={busySelection}
                  busyGeneration={busyGeneration}
                  onSelectSubmission={handleSelectSubmission}
                  onSelectionChange={handleSelectionChange}
                  onGenerate={handleGenerate}
                  onDownload={handleDownload}
                />
              </WorkspaceShell>
            </Protected>
          }
        />

        <Route
          path="/admin"
          element={
            <Protected role="admin" user={user}>
              <WorkspaceShell
                user={user!}
                title="Admin Studio"
                subtitle="Keep BA access tight and templates sharp."
                navItems={[{ to: "/admin", label: "Admin Studio" }]}
                actions={<span className="topline-stat">{templates.length} templates</span>}
                onLogout={clearSession}
              >
                <AdminStudioPage
                  users={users}
                  templates={templates}
                  busy={false}
                  onCreateBa={handleCreateBa}
                  onUpdateUser={handleUpdateUser}
                  onCreateTemplate={handleCreateTemplate}
                  onUpdateTemplate={handleUpdateTemplate}
                  onDeleteTemplate={handleDeleteTemplate}
                />
              </WorkspaceShell>
            </Protected>
          }
        />

        <Route path="/" element={<Navigate to={user?.role === "admin" ? "/admin" : "/ba/intake"} replace />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </>
  );
}

function Protected({
  user,
  role,
  children,
}: {
  user: User | null;
  role: User["role"];
  children: ReactElement;
}) {
  if (!user) return <Navigate to="/login" replace />;
  if (user.role !== role) return <Navigate to={user.role === "admin" ? "/admin" : "/ba/intake"} replace />;
  return children;
}

function routeByRole(role: User["role"], pathname: string, navigate: ReturnType<typeof useNavigate>) {
  if (role === "admin" && pathname !== "/admin") {
    navigate("/admin", { replace: true });
  }
  if (role === "ba" && !pathname.startsWith("/ba/")) {
    navigate("/ba/intake", { replace: true });
  }
}
