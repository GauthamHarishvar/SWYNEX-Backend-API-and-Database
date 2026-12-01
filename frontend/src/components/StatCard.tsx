import React from "react";

interface StatCardProps {
  label: string;
  value: string | number;
  helperText?: string;
}

export const StatCard: React.FC<StatCardProps> = ({
  label,
  value,
  helperText,
}) => {
  return (
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
      <p className="text-xs font-medium uppercase tracking-wide text-slate-500">
        {label}
      </p>
      <p className="mt-2 text-2xl font-semibold text-slate-900">{value}</p>
      {helperText && <p className="mt-1 text-xs text-slate-500">{helperText}</p>}
    </div>
  );
};
