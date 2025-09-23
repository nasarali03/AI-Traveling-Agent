const API_BASE_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

class ApiError extends Error {
  constructor(message, status) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

const apiRequest = async (endpoint, options = {}) => {
  const url = `${API_BASE_URL}${endpoint}`;

  const defaultOptions = {
    headers: {
      "Content-Type": "application/json",
    },
  };

  const config = {
    ...defaultOptions,
    ...options,
    headers: {
      ...defaultOptions.headers,
      ...options.headers,
    },
  };

  try {
    const response = await fetch(url, config);

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new ApiError(
        errorData.detail || `HTTP error! status: ${response.status}`,
        response.status
      );
    }

    return await response.json();
  } catch (error) {
    if (error instanceof ApiError) {
      throw error;
    }

    // Network or other errors
    throw new ApiError(
      "Network error. Please check your connection and try again.",
      0
    );
  }
};

// Health check
export const checkHealth = async () => {
  return apiRequest("/api/v1/health");
};

// Test endpoint
export const testConnection = async () => {
  return apiRequest("/api/v1/test");
};

// Send travel query
export const sendTravelQuery = async (query) => {
  if (!query || query.trim().length === 0) {
    throw new ApiError("Query cannot be empty", 400);
  }

  return apiRequest("/api/v1/query", {
    method: "POST",
    body: JSON.stringify({ query: query.trim() }),
  });
};

// Authentication API functions
export const login = async (email, password) => {
  return apiRequest("/api/v1/auth/login", {
    method: "POST",
    body: JSON.stringify({ email, password }),
  });
};

export const signup = async (userData) => {
  return apiRequest("/api/v1/auth/signup", {
    method: "POST",
    body: JSON.stringify({
      email: userData.email,
      password: userData.password,
      first_name: userData.firstName,
      last_name: userData.lastName,
    }),
  });
};

export const googleLogin = async (idToken) => {
  return apiRequest("/api/v1/auth/google-login", {
    method: "POST",
    body: JSON.stringify({ id_token: idToken }),
  });
};

export const forgotPassword = async (email) => {
  return apiRequest("/api/v1/auth/forgot-password", {
    method: "POST",
    body: JSON.stringify({ email }),
  });
};

export const resetPassword = async (oobCode, newPassword) => {
  return apiRequest("/api/v1/auth/reset-password", {
    method: "POST",
    body: JSON.stringify({ oob_code: oobCode, new_password: newPassword }),
  });
};

export const getCurrentUser = async (token) => {
  return apiRequest("/api/v1/auth/me", {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
};

export const updateUserProfile = async (token, profileData) => {
  return apiRequest("/api/v1/auth/me", {
    method: "PUT",
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(profileData),
  });
};

export const deleteAccount = async (token) => {
  return apiRequest("/api/v1/auth/me", {
    method: "DELETE",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
};

export const verifyToken = async (token) => {
  return apiRequest("/api/v1/auth/verify-token", {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
};

// Protected endpoint example (requires authentication)
export const getProtectedData = async (token) => {
  return apiRequest("/api/v1/protected", {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
};

export { ApiError };
