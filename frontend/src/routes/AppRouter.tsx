import React from "react";
import { Navigate, Route, Routes } from "react-router-dom";
import { PlaceholderPage } from "../components/PlaceholderPage";
import { ProtectedRoute } from "../components/ProtectedRoute";
import { DashboardLayout } from "../layouts/DashboardLayout";
import { AdminDashboard } from "../pages/admin/AdminDashboard";
import { LandingPage } from "../pages/auth/LandingPage";
import { LoginPage } from "../pages/auth/LoginPage";
import { RegisterPage } from "../pages/auth/RegisterPage";
import { StaffDashboard } from "../pages/staff/StaffDashboard";
import { StudentDashboard } from "../pages/student/StudentDashboard";

export const AppRouter: React.FC = () => {
  return (
    <Routes>
      {/* Public Routes */}
      <Route path="/" element={<LandingPage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />

      {/* Student Routes */}
      <Route
        path="/student"
        element={
          <ProtectedRoute allowedRoles={["STUDENT"]}>
            <DashboardLayout />
          </ProtectedRoute>
        }
      >
        <Route index element={<Navigate to="dashboard" replace />} />
        <Route path="dashboard" element={<StudentDashboard />} />
        <Route
          path="report"
          element={
            <PlaceholderPage
              title="Report New Issue"
              description="Submit a campus maintenance complaint with category, location, description, and images."
              plannedEndpoints={[
                "GET /api/v1/categories",
                "GET /api/v1/locations",
                "POST /api/v1/issues",
              ]}
              plannedFeatures={[
                "Category & standardized campus location dropdowns",
                "Image upload validation (JPG/PNG/WEBP up to 5 MB)",
                "Automatic issue tracking number (CF-YYYY-NNNN)",
              ]}
            />
          }
        />
        <Route
          path="issues"
          element={
            <PlaceholderPage
              title="My Issues"
              description="Searchable and filterable list of complaints you have submitted."
              plannedEndpoints={["GET /api/v1/issues"]}
              plannedFeatures={[
                "Status and priority filtering",
                "Paginated table with issue number and timestamps",
              ]}
            />
          }
        />
        <Route
          path="issues/:issueId"
          element={
            <PlaceholderPage
              title="Issue Details"
              description="Inspect full complaint details, attachments, workflow stepper, and resolution notes."
              plannedEndpoints={[
                "GET /api/v1/issues/{issue_id}",
                "PATCH /api/v1/issues/{issue_id}",
              ]}
              plannedFeatures={[
                "Visual status timeline from SUBMITTED to CLOSED",
                "Confirm issue closure after resolution",
              ]}
            />
          }
        />
        <Route
          path="notifications"
          element={
            <PlaceholderPage
              title="Notification Center"
              description="Stay informed when your reported issues are acknowledged, assigned, or resolved."
              plannedEndpoints={[
                "GET /api/v1/notifications",
                "PATCH /api/v1/notifications/{notification_id}/read",
              ]}
              plannedFeatures={["Unread filter", "Mark notification as read"]}
            />
          }
        />
        <Route
          path="feedback"
          element={
            <PlaceholderPage
              title="Feedback Page"
              description="Rate and review maintenance resolutions once an issue reaches RESOLVED or CLOSED."
              plannedEndpoints={[
                "POST /api/v1/feedback",
                "GET /api/v1/feedback/{issue_id}",
              ]}
              plannedFeatures={["1-5 star rating", "Post-resolution comments"]}
            />
          }
        />
        <Route
          path="profile"
          element={
            <PlaceholderPage
              title="Student Profile"
              description="View your account role and update editable personal details."
              plannedEndpoints={[
                "GET /api/v1/auth/me",
                "PATCH /api/v1/users/{user_id}",
              ]}
              plannedFeatures={["Update display name and department"]}
            />
          }
        />
      </Route>

      {/* Administrator Routes */}
      <Route
        path="/admin"
        element={
          <ProtectedRoute allowedRoles={["ADMIN"]}>
            <DashboardLayout />
          </ProtectedRoute>
        }
      >
        <Route index element={<Navigate to="dashboard" replace />} />
        <Route path="dashboard" element={<AdminDashboard />} />
        <Route
          path="issues"
          element={
            <PlaceholderPage
              title="All Issues"
              description="Campus-wide issue registry with search and multi-facet filtering."
              plannedEndpoints={["GET /api/v1/issues"]}
              plannedFeatures={[
                "Filter by category, location, priority, status, and assignee",
                "Paginated sorting and quick triage actions",
              ]}
            />
          }
        />
        <Route
          path="issues/:issueId"
          element={
            <PlaceholderPage
              title="Issue Management"
              description="Acknowledge, prioritize, reject, or inspect audit history for a specific issue."
              plannedEndpoints={[
                "GET /api/v1/issues/{issue_id}",
                "PATCH /api/v1/issues/{issue_id}",
                "GET /api/v1/audit-logs",
              ]}
              plannedFeatures={[
                "Priority adjustment and status transitions",
                "Immutable audit log timeline",
              ]}
            />
          }
        />
        <Route
          path="assignments"
          element={
            <PlaceholderPage
              title="Staff Assignment"
              description="Dispatch acknowledged issues to available maintenance staff members."
              plannedEndpoints={[
                "POST /api/v1/assignments",
                "GET /api/v1/assignments",
                "GET /api/v1/users?role=MAINTENANCE_STAFF",
              ]}
              plannedFeatures={[
                "Assign or reassign maintenance technicians",
                "Include dispatch notes for staff",
              ]}
            />
          }
        />
        <Route
          path="users"
          element={
            <PlaceholderPage
              title="User Management"
              description="Create maintenance staff or admin accounts and manage account status."
              plannedEndpoints={[
                "GET /api/v1/users",
                "POST /api/v1/users",
                "PATCH /api/v1/users/{user_id}",
                "DELETE /api/v1/users/{user_id}",
              ]}
              plannedFeatures={[
                "Role filtering (STUDENT, ADMIN, MAINTENANCE_STAFF)",
                "Provision staff accounts and deactivate users",
              ]}
            />
          }
        />
        <Route
          path="taxonomy"
          element={
            <PlaceholderPage
              title="Categories & Locations Management"
              description="Maintain standardized issue categories and campus building/room directories."
              plannedEndpoints={[
                "GET /api/v1/categories",
                "POST /api/v1/categories",
                "PATCH /api/v1/categories/{category_id}",
                "GET /api/v1/locations",
                "POST /api/v1/locations",
                "PATCH /api/v1/locations/{location_id}",
              ]}
              plannedFeatures={[
                "Add/deactivate maintenance categories",
                "Manage building, floor, room, and location codes",
              ]}
            />
          }
        />
        <Route
          path="analytics"
          element={
            <PlaceholderPage
              title="Analytics Dashboard"
              description="Detailed operational charts for issue volume, categories, and resolution SLAs."
              plannedEndpoints={[
                "GET /api/v1/analytics/overview",
                "GET /api/v1/analytics/issues-by-category",
                "GET /api/v1/analytics/issues-by-status",
                "GET /api/v1/analytics/resolution-statistics",
              ]}
              plannedFeatures={[
                "Interactive Recharts visualizations",
                "Resolution timing by priority",
              ]}
            />
          }
        />
      </Route>

      {/* Maintenance Staff Routes */}
      <Route
        path="/staff"
        element={
          <ProtectedRoute allowedRoles={["MAINTENANCE_STAFF"]}>
            <DashboardLayout />
          </ProtectedRoute>
        }
      >
        <Route index element={<Navigate to="dashboard" replace />} />
        <Route path="dashboard" element={<StaffDashboard />} />
        <Route
          path="issues"
          element={
            <PlaceholderPage
              title="Assigned Issues"
              description="Work orders assigned to your technician account."
              plannedEndpoints={[
                "GET /api/v1/issues",
                "GET /api/v1/assignments",
              ]}
              plannedFeatures={[
                "Prioritized queue of assigned maintenance tasks",
                "Filter by ASSIGNED, IN_PROGRESS, and RESOLVED",
              ]}
            />
          }
        />
        <Route
          path="issues/:issueId"
          element={
            <PlaceholderPage
              title="Staff Issue Details"
              description="Inspect problem description, location code, dispatch notes, and photos."
              plannedEndpoints={["GET /api/v1/issues/{issue_id}"]}
              plannedFeatures={["Attachment gallery", "Exact campus location details"]}
            />
          }
        />
        <Route
          path="issues/:issueId/update"
          element={
            <PlaceholderPage
              title="Update Work Status"
              description="Transition assigned work orders to IN_PROGRESS or RESOLVED with resolution notes."
              plannedEndpoints={[
                "PATCH /api/v1/issues/{issue_id}",
                "PATCH /api/v1/assignments/{assignment_id}",
              ]}
              plannedFeatures={[
                "Permitted transitions: ASSIGNED -> IN_PROGRESS -> RESOLVED",
                "Mandatory resolution summary on completion",
              ]}
            />
          }
        />
        <Route
          path="profile"
          element={
            <PlaceholderPage
              title="Staff Profile"
              description="View maintenance unit details and update editable profile fields."
              plannedEndpoints={[
                "GET /api/v1/auth/me",
                "PATCH /api/v1/users/{user_id}",
              ]}
              plannedFeatures={["Update display name and trade department"]}
            />
          }
        />
      </Route>

      {/* Fallback */}
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
};
