import React from "react";
import { IssueStatus } from "../types";
import { STATUS_BADGE_CLASSES } from "../utils/roleHelpers";

export const StatusBadge: React.FC<{ status: IssueStatus }> = ({ status }) => {
  return (
    <span
      className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ring-1 ring-inset ${STATUS_BADGE_CLASSES[status]}`}
    >
      {status.replace("_", " ")}
    </span>
  );
};
