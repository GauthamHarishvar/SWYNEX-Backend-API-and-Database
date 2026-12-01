export type UserRole = "STUDENT" | "ADMIN" | "MAINTENANCE_STAFF";

export type IssueStatus =
  | "SUBMITTED"
  | "ACKNOWLEDGED"
  | "ASSIGNED"
  | "IN_PROGRESS"
  | "RESOLVED"
  | "CLOSED"
  | "REJECTED";

export type IssuePriority = "LOW" | "MEDIUM" | "HIGH" | "CRITICAL";

export interface UserSummary {
  id: string;
  name: string;
  email: string;
  role: UserRole;
  department?: string | null;
  is_active?: boolean;
  created_at?: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  expires_in: number;
  user: UserSummary;
}

export interface PaginationMeta {
  page: number;
  limit: number;
  total: number;
  total_pages: number;
}

export interface PaginatedResponse<T> {
  items: T[];
  pagination: PaginationMeta;
}

export interface AttachmentMeta {
  filename: string;
  url: string;
  content_type: string;
  size_bytes: number;
  uploaded_at?: string;
}

export interface IssueItem {
  id: string;
  issue_number: string;
  title: string;
  description: string;
  category_id: string;
  location_id: string;
  reported_by: string;
  assigned_to?: string | null;
  priority: IssuePriority;
  status: IssueStatus;
  attachments: AttachmentMeta[];
  resolution_notes?: string | null;
  created_at: string;
  updated_at: string;
  resolved_at?: string | null;
}

export interface AnalyticsOverview {
  total_issues: number;
  pending_issues: number;
  in_progress_issues: number;
  resolved_issues: number;
  rejected_issues: number;
  average_feedback_rating: number | null;
}

export interface ApiErrorEnvelope {
  error: {
    code: string;
    message: string;
    details?: unknown;
  };
}
