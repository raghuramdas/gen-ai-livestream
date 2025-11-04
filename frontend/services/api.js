/**
 * API service for GenFeed backend
 */

// TODO: Replace with your actual API URL
const API_BASE_URL = process.env.EXPO_PUBLIC_API_URL || 'http://localhost:8000';

// Mock auth token for development
// TODO: Replace with actual auth provider (Clerk/Supabase)
const getAuthToken = () => {
  return 'mock_token_for_development';
};

/**
 * Make authenticated API request
 */
const apiRequest = async (endpoint, options = {}) => {
  const token = getAuthToken();

  const headers = {
    'Content-Type': 'application/json',
    ...options.headers,
  };

  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || `API Error: ${response.status}`);
  }

  return response.json();
};

// ==================== GENERATION ====================

export const generateVideo = async (prompt, style = 'realistic') => {
  return apiRequest('/api/generate', {
    method: 'POST',
    body: JSON.stringify({ prompt, style }),
  });
};

export const checkGenerationStatus = async (jobId) => {
  return apiRequest(`/api/generate/status/${jobId}`);
};

// ==================== FEED ====================

export const getFeed = async (page = 1, limit = 20, sortBy = 'recent') => {
  return apiRequest(`/api/feed?page=${page}&limit=${limit}&sort_by=${sortBy}`);
};

export const getVideo = async (videoId) => {
  return apiRequest(`/api/feed/${videoId}`);
};

export const getUserVideos = async (username, page = 1, limit = 20) => {
  return apiRequest(`/api/feed/user/${username}?page=${page}&limit=${limit}`);
};

// ==================== USER ====================

export const getCurrentUser = async () => {
  return apiRequest('/api/user/me');
};

export const updateCurrentUser = async (userData) => {
  return apiRequest('/api/user/me', {
    method: 'PUT',
    body: JSON.stringify(userData),
  });
};

export const getUserProfile = async (username) => {
  return apiRequest(`/api/user/${username}`);
};

export const getUserStats = async (username) => {
  return apiRequest(`/api/user/${username}/stats`);
};

// ==================== SOCIAL ====================

export const likeVideo = async (videoId) => {
  return apiRequest(`/api/like/${videoId}`, {
    method: 'POST',
  });
};

export const unlikeVideo = async (videoId) => {
  return apiRequest(`/api/like/${videoId}`, {
    method: 'DELETE',
  });
};

export const addComment = async (videoId, text, parentId = null) => {
  return apiRequest(`/api/comment/${videoId}`, {
    method: 'POST',
    body: JSON.stringify({ text, parent_id: parentId }),
  });
};

export const getComments = async (videoId) => {
  return apiRequest(`/api/comments/${videoId}`);
};

export const deleteComment = async (commentId) => {
  return apiRequest(`/api/comment/${commentId}`, {
    method: 'DELETE',
  });
};

export const remixVideo = async (videoId) => {
  return apiRequest(`/api/remix/${videoId}`, {
    method: 'POST',
  });
};

export default {
  generateVideo,
  checkGenerationStatus,
  getFeed,
  getVideo,
  getUserVideos,
  getCurrentUser,
  updateCurrentUser,
  getUserProfile,
  getUserStats,
  likeVideo,
  unlikeVideo,
  addComment,
  getComments,
  deleteComment,
  remixVideo,
};
