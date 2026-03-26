import { useState, useCallback } from "react";
import { analyzeEmotionalState } from "../utils/api";
import { useApi } from "./useApi";

/**
 * Analysis state management and orchestration hook
 * Manages the complete analysis workflow from input to results
 */
export const useAnalysis = () => {
  const [textInput, setTextInput] = useState("");
  const [sessionDurationMinutes, setSessionDurationMinutes] = useState(0);
  const [userId, setUserId] = useState("user_" + Date.now());
  const [analysisResult, setAnalysisResult] = useState(null);
  const [step, setStep] = useState("input"); // input | loading | results | error

  const apiCall = useApi(analyzeEmotionalState);

  // Start analysis with text and optional audio
  const performAnalysis = useCallback(
    async (audioBlob = null) => {
      if (!textInput.trim()) {
        apiCall.error ||
          console.error("Text input is required");
        return;
      }

      setStep("loading");

      try {
        const result = await apiCall.execute({
          text: textInput,
          audio: audioBlob,
          sessionDurationMinutes,
          userId
        });

        setAnalysisResult(result);
        setStep("results");
      } catch (err) {
        console.error("Analysis failed:", err);
        setStep("error");
      }
    },
    [textInput, sessionDurationMinutes, userId, apiCall]
  );

  // Reset for new analysis
  const startNewAnalysis = useCallback(() => {
    setTextInput("");
    setSessionDurationMinutes(0);
    setAnalysisResult(null);
    setStep("input");
    apiCall.reset();
  }, [apiCall]);

  // Get current state summary
  const getCurrentState = useCallback(() => {
    return {
      step,
      hasInput: textInput.trim().length > 0,
      sessionDurationMinutes,
      isLoading: apiCall.loading,
      hasError: apiCall.error !== null,
      error: apiCall.error,
      analysisResult,
      hasResults: analysisResult !== null
    };
  }, [step, textInput, sessionDurationMinutes, apiCall, analysisResult]);

  return {
    // Input management
    textInput,
    setTextInput,
    sessionDurationMinutes,
    setSessionDurationMinutes,
    userId,
    setUserId,

    // Workflow
    performAnalysis,
    startNewAnalysis,

    // State
    step,
    analysisResult,
    isLoading: apiCall.loading,
    error: apiCall.error,
    getCurrentState
  };
};

export default useAnalysis;
