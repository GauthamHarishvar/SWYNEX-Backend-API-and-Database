import { apiClient } from "./apiClient";
import { TokenResponse, UserSummary } from "../types";

export interface LoginPayload {
  email: string;
  password: string;
}

export interface RegisterPayload {
  name: string;
  email: string;
  password: string;
  department?: string;
}

export const authService = {
  async login(payload: LoginPayload): Promise<TokenResponse> {
    const { data } = await apiClient.post<TokenResponse>("/auth/login", payload);
    return data;
  },

  async register(payload: RegisterPayload): Promise<UserSummary> {
    const { data } = await apiClient.post<UserSummary>("/auth/register", payload);
    return data;
  },

  async getCurrentUser(): Promise<UserSummary> {
    const { data } = await apiClient.get<UserSummary>("/auth/me");
    return data;
  },

  async checkHealth(): Promise<{ status: string; database: string; service: string }> {
    const { data } = await apiClient.get("/health");
    return data;
  },
};
