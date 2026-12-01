import { apiClient } from "./apiClient";
import { AnalyticsOverview } from "../types";

export const analyticsService = {
  async getOverview(): Promise<AnalyticsOverview> {
    const { data } = await apiClient.get<AnalyticsOverview>("/analytics/overview");
    return data;
  },
};
