import React, { createContext, useCallback, useEffect, useState } from "react";
import { AUTH_TOKEN_STORAGE_KEY } from "../services/apiClient";
import { authService, LoginPayload } from "../services/authService";
import { UserRole, UserSummary } from "../types";

interface AuthContextValue {
  user: UserSummary | null;
  isAuthenticated: boolean;
  isPreviewMode: boolean;
  isLoading: boolean;
  login: (payload: LoginPayload) => Promise<UserSummary>;
  enterUiPreview: (role: UserRole) => void;
  logout: () => void;
}

export const AuthContext = createContext<AuthContextValue | undefined>(undefined);

const PREVIEW_USERS: Record<UserRole, UserSummary> = {
  STUDENT: {
    id: "preview-student",
    name: "Aarav Sharma (UI Preview)",
    email: "student.preview@campus.edu",
    role: "STUDENT",
    department: "Computer Science",
  },
  ADMIN: {
    id: "preview-admin",
    name: "Meera Nair (UI Preview)",
    email: "admin.preview@campus.edu",
    role: "ADMIN",
    department: "Campus Facilities",
  },
  MAINTENANCE_STAFF: {
    id: "preview-staff",
    name: "Rohan Verma (UI Preview)",
    email: "staff.preview@campus.edu",
    role: "MAINTENANCE_STAFF",
    department: "Plumbing & Electrical",
  },
};

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<UserSummary | null>(null);
  const [isPreviewMode, setIsPreviewMode] = useState<boolean>(false);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  useEffect(() => {
    const token = localStorage.getItem(AUTH_TOKEN_STORAGE_KEY);
    if (!token) {
      setIsLoading(false);
      return;
    }

    authService
      .getCurrentUser()
      .then((profile) => {
        setUser(profile);
        setIsPreviewMode(false);
      })
      .catch(() => {
        localStorage.removeItem(AUTH_TOKEN_STORAGE_KEY);
        setUser(null);
      })
      .finally(() => setIsLoading(false));
  }, []);

  const login = useCallback(async (payload: LoginPayload): Promise<UserSummary> => {
    const response = await authService.login(payload);
    localStorage.setItem(AUTH_TOKEN_STORAGE_KEY, response.access_token);
    setIsPreviewMode(false);
    setUser(response.user);
    return response.user;
  }, []);

  // Client-only UI preview helper for evaluating Task 1 dashboard layouts without backend auth.
  const enterUiPreview = useCallback((role: UserRole) => {
    localStorage.removeItem(AUTH_TOKEN_STORAGE_KEY);
    setIsPreviewMode(true);
    setUser(PREVIEW_USERS[role]);
  }, []);

  const logout = useCallback(() => {
    localStorage.removeItem(AUTH_TOKEN_STORAGE_KEY);
    setIsPreviewMode(false);
    setUser(null);
  }, []);

  return (
    <AuthContext.Provider
      value={{
        user,
        isAuthenticated: user !== null,
        isPreviewMode,
        isLoading,
        login,
        enterUiPreview,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};
