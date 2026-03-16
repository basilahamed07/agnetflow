export type Role = "admin" | "ba";

export interface User {
  id: number;
  email: string;
  full_name: string;
  role: Role;
  is_active: boolean;
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}

export interface Submission {
  id: number;
  source_type: "document" | "email" | string;
  original_filename: string | null;
  email_subject: string | null;
  status: string;
  extracted_count: number;
  error_message: string | null;
  created_at: string;
  processed_at: string | null;
}

export interface ExtractedItem {
  id: number;
  submission_id: number;
  title: string;
  description: string;
  context: string | null;
  ai_confidence: number | null;
  is_selected: boolean;
  selected_order: number | null;
}

export interface SubmissionDetail extends Submission {
  extracted_items: ExtractedItem[];
}

export interface Template {
  id: number;
  name: string;
  description: string | null;
  body: string;
  is_default: boolean;
}

export interface GeneratedDocument {
  id: number;
  submission_id: number;
  template_id: number;
  generated_by: number;
  selected_item_ids: number[];
  status: string;
  file_path: string | null;
  created_at: string;
}

export interface MessageBubble {
  id: string;
  role: "system" | "user" | "assistant";
  title?: string;
  body: string;
  tone?: "default" | "success" | "warning";
}
