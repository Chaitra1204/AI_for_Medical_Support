/**
 * API Configuration and Request Utilities
 * Handles all backend communication
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api";

/**
 * Health check - verify backend is running
 */
export const healthCheck = async () => {
  try {
    const response = await fetch(`${API_BASE_URL.replace("/api", "")}/health`);
    return response.ok;
  } catch (error) {
    console.error("Health check failed:", error);
    return false;
  }
};

/**
 * Analyze mental health data
 * Sends text, audio, and session info to backend
 * 
 * @param {Object} data - Analysis data
 * @param {string} data.text - User's text input
 * @param {Blob} data.audio - Audio file (optional)
 * @param {number} data.sessionDurationMinutes - Minutes of continuous activity
 * @param {string} data.userId - Unique user ID
 * @returns {Promise<Object>} - Analysis result from backend
 */
export const analyzeEmotionalState = async ({
  text,
  audio = null,
  sessionDurationMinutes = 0,
  userId = "user_" + Date.now()
}) => {
  const formData = new FormData();
  formData.append("text", text);
  formData.append("session_duration_minutes", sessionDurationMinutes);
  formData.append("user_id", userId);

  if (audio) {
    formData.append("audio_file", audio, "recording.wav");
  }

  const response = await fetch(`${API_BASE_URL}/analyze`, {
    method: "POST",
    body: formData,
    headers: {
      // Don't set Content-Type - browser will set it with boundary
    }
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Analysis failed");
  }

  return response.json();
};

/**
 * Format error message for user display
 */
export const formatErrorMessage = (error) => {
  if (error instanceof Error) {
    return error.message;
  }
  return "An unexpected error occurred. Please try again.";
};

/**
 * Validate text input
 */
export const validateTextInput = (text) => {
  const minLength = 10;
  const maxLength = 10000;

  if (!text || text.trim().length < minLength) {
    return {
      valid: false,
      error: `Please write at least ${minLength} characters`
    };
  }

  if (text.length > maxLength) {
    return {
      valid: false,
      error: `Text exceeds maximum length of ${maxLength} characters`
    };
  }

  return { valid: true };
};

/**
 * Validate audio blob
 */
export const validateAudioBlob = (audio) => {
  const maxSizeMB = 50;
  const maxSizeBytes = maxSizeMB * 1024 * 1024;

  if (!audio) {
    return { valid: true }; // Audio is optional
  }

  if (audio.size > maxSizeBytes) {
    return {
      valid: false,
      error: `Audio file exceeds ${maxSizeMB}MB limit`
    };
  }

  if (!["audio/wav", "audio/mpeg", "audio/mp3", "audio/flac"].includes(audio.type)) {
    return {
      valid: false,
      error: "Unsupported audio format. Please use WAV, MP3, or FLAC."
    };
  }

  return { valid: true };
};

export default {
  healthCheck,
  analyzeEmotionalState,
  formatErrorMessage,
  validateTextInput,
  validateAudioBlob,
  API_BASE_URL
};
