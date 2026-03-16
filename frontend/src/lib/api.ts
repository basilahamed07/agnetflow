import type {
  ExtractedItem,
  GeneratedDocument,
  Submission,
  SubmissionDetail,
  Template,
  TokenResponse,
  User,
} from "./types";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api/v1";

export class ApiError extends Error {
  status: number;

  constructor(message: string, status: number) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

async function request<T>(path: string, init: RequestInit = {}, token?: string): Promise<T> {
  const headers = new Headers(init.headers);
  if (token) headers.set("Authorization", `Bearer ${token}`);

  const isFormData = init.body instanceof FormData;
  const isSearchParams = init.body instanceof URLSearchParams;
  if (!isFormData && !isSearchParams && init.body && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    headers,
  });

  const contentType = response.headers.get("content-type") ?? "";
  const isJson = contentType.includes("application/json");
  const payload = isJson ? await response.json() : await response.text();

  if (!response.ok) {
    const detail =
      typeof payload === "object" && payload !== null && "detail" in payload ? payload.detail : null;
    const message = typeof detail === "string" ? detail : `Request failed with status ${response.status}`;
    throw new ApiError(message, response.status);
  }

  return payload as T;
}

export const api = {
  baseUrl: API_BASE_URL,

  login(email: string, password: string) {
    const form = new URLSearchParams();
    form.set("username", email);
    form.set("password", password);
    return request<TokenResponse>("/auth/login", { method: "POST", body: form });
  },

  getCurrentUser(token: string) {
    return request<User>("/auth/me", {}, token);
  },

  registerBa(
    token: string,
    payload: { email: string; full_name: string; password: string; role: "ba" },
  ) {
    return request<User>(
      "/auth/register",
      {
        method: "POST",
        body: JSON.stringify(payload),
      },
      token,
    );
  },

  listUsers(token: string) {
    return request<User[]>("/users", {}, token);
  },

  updateUser(token: string, userId: number, payload: Partial<Pick<User, "full_name" | "role" | "is_active">>) {
    return request<User>(
      `/users/${userId}`,
      {
        method: "PUT",
        body: JSON.stringify(payload),
      },
      token,
    );
  },

  listTemplates(token: string) {
    return request<Template[]>("/templates", {}, token);
  },

  createTemplate(
    token: string,
    payload: { name: string; description: string | null; body: string; is_default: boolean },
  ) {
    return request<Template>(
      "/templates",
      {
        method: "POST",
        body: JSON.stringify(payload),
      },
      token,
    );
  },

  updateTemplate(
    token: string,
    templateId: number,
    payload: Partial<{ name: string; description: string | null; body: string; is_default: boolean }>,
  ) {
    return request<Template>(
      `/templates/${templateId}`,
      {
        method: "PUT",
        body: JSON.stringify(payload),
      },
      token,
    );
  },

  deleteTemplate(token: string, templateId: number) {
    return request<void>(
      `/templates/${templateId}`,
      {
        method: "DELETE",
      },
      token,
    );
  },

  listSubmissions(token: string) {
    return request<Submission[]>("/submissions", {}, token);
  },

  getSubmission(token: string, submissionId: number) {
    return request<SubmissionDetail>(`/submissions/${submissionId}`, {}, token);
  },

  getExtractedItems(token: string, submissionId: number) {
    return request<ExtractedItem[]>(`/submissions/${submissionId}/extracted-items`, {}, token);
  },

  createSubmission(
    token: string,
    payload:
      | { file: File; emailSubject?: string | null }
      | { emailText: string; emailSubject?: string | null },
  ) {
    const form = new FormData();
    if ("file" in payload) {
      form.set("file", payload.file);
      if (payload.emailSubject) form.set("email_subject", payload.emailSubject);
    } else {
      form.set("email_text", payload.emailText);
      if (payload.emailSubject) form.set("email_subject", payload.emailSubject);
    }
    return request<Submission>(
      "/submissions",
      {
        method: "POST",
        body: form,
      },
      token,
    );
  },

  selectItems(token: string, submissionId: number, itemIds: number[]) {
    return request<ExtractedItem[]>(
      `/submissions/${submissionId}/select-items`,
      {
        method: "POST",
        body: JSON.stringify({ item_ids: itemIds }),
      },
      token,
    );
  },

  createGeneratedDocument(
    token: string,
    payload: { submission_id: number; template_id: number; selected_item_ids: number[] },
  ) {
    return request<GeneratedDocument>(
      "/generated-documents",
      {
        method: "POST",
        body: JSON.stringify(payload),
      },
      token,
    );
  },

  getGeneratedDocument(token: string, documentId: number) {
    return request<GeneratedDocument>(`/generated-documents/${documentId}`, {}, token);
  },

  async downloadGeneratedDocument(token: string, documentId: number) {
    const response = await fetch(`${API_BASE_URL}/generated-documents/${documentId}/download`, {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      throw new ApiError("The DOCX file is not ready to download.", response.status);
    }
    return response.blob();
  },
};
