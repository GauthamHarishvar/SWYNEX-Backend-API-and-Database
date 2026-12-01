import { apiClient } from "./apiClient";
import { IssueItem, IssueStatus, PaginatedResponse } from "../types";

export interface IssueListParams {
  status?: IssueStatus;
  priority?: string;
  search?: string;
  page?: number;
  limit?: number;
}

export const issueService = {
  async listIssues(params: IssueListParams = {}): Promise<PaginatedResponse<IssueItem>> {
    const { data } = await apiClient.get<PaginatedResponse<IssueItem>>("/issues", { params });
    return data;
  },

  async getIssueById(issueId: string): Promise<IssueItem> {
    const { data } = await apiClient.get<IssueItem>(`/issues/${issueId}`);
    return data;
  },
};
