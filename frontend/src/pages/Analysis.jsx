/**
 * Analysis Page
 * Main dashboard for mental health check-in
 * Two-column layout: Main input area + sidebar metrics
 */

import React, { useState, useEffect } from "react";
import { useAnalysis } from "../hooks/useAnalysis";
import { useAudio } from "../hooks/useAudio";
import { validateTextInput, validateAudioBlob, healthCheck } from "../utils/api";

// Components
import TextReflection from "../components/TextReflection";
import AudioRecorder from "../components/AudioRecorder";
import EmotionalInsight from "../components/EmotionalInsight";
import VitalityScore from "../components/VitalityScore";
import BurnoutRisk from "../components/BurnoutRisk";
import CopingCard from "../components/CopingCard";
import EscalationAlert from "../components/EscalationAlert";
import SedentaryTimer from "../components/SedentaryTimer";

const Analysis = () => {
  const analysis = useAnalysis();
  const audioHook = useAudio();
  const [backendError, setBackendError] = useState(null);
  const [sessionStartTime] = useState(Date.now());

  // Check backend health on mount
  useEffect(() => {
    const checkBackend = async () => {
      const isHealthy = await healthCheck();
      if (!isHealthy) {
        setBackendError(
          "Backend service unavailable. Please ensure the server is running on localhost:8000"
        );
      }
    };

    checkBackend();
  }, []);

  // Handle form submission
  const handleAnalyzeClick = async () => {
    // Validate text input
    const textValidation = validateTextInput(analysis.textInput);
    if (!textValidation.valid) {
      alert(textValidation.error);
      return;
    }

    // Validate audio if provided
    if (audioHook.audioBlob) {
      const audioValidation = validateAudioBlob(audioHook.audioBlob);
      if (!audioValidation.valid) {
        alert(audioValidation.error);
        return;
      }
    }

    // Calculate session duration
    const sessionDurationMs = Date.now() - sessionStartTime;
    const sessionDurationMinutes = Math.round(sessionDurationMs / 60000);

    // Perform analysis
    try {
      await analysis.performAnalysis(audioHook.audioBlob);
      // Clear audio after successful submission
      audioHook.clearAudio();
    } catch (error) {
      alert("Analysis failed. Please try again.");
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-emerald-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-slate-200">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-slate-900">Mental Health Check-In</h1>
              <p className="text-sm text-slate-600 mt-1">
                AI-powered emotional and vocal analysis for your wellbeing
              </p>
            </div>
            {analysis.isLoading && (
              <div className="flex items-center gap-2 text-emerald-600">
                <div className="w-2 h-2 bg-emerald-500 rounded-full animate-pulse" />
                <span className="text-sm font-medium">Analyzing...</span>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Backend Error Banner */}
      {backendError && (
        <div className="bg-red-50 border-b border-red-200">
          <div className="max-w-7xl mx-auto px-6 py-3">
            <p className="text-sm text-red-800">{backendError}</p>
          </div>
        </div>
      )}

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-6 py-8">
        <div className="grid grid-cols-3 gap-8">
          {/* Main Content Area (2 columns) */}
          <div className="col-span-2">
            {analysis.step === "input" && (
              <div className="space-y-8">
                {/* Check-in Form */}
                <div className="bg-white rounded-lg shadow-md p-8 border border-slate-200">
                  <h2 className="text-2xl font-bold text-slate-900 mb-6">
                    How Can We Help You Today?
                  </h2>

                  <div className="space-y-6">
                    {/* Text Input */}
                    <TextReflection
                      value={analysis.textInput}
                      onChange={analysis.setTextInput}
                      disabled={analysis.isLoading}
                    />

                    {/* Audio Input */}
                    <div className="pt-4 border-t border-slate-200">
                      <AudioRecorder
                        onAudioCaptured={(blob) => {
                          // Audio is captured by the hook
                        }}
                        disabled={analysis.isLoading}
                      />
                    </div>

                    {/* Session Duration Info */}
                    <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
                      <p className="text-sm text-blue-800">
                        <strong>💡 Tip:</strong> If you've been working for a while, mention
                        how long you've been sitting or working continuously. This helps us
                        understand sedentary stress patterns.
                      </p>
                    </div>

                    {/* Submit Button */}
                    <button
                      onClick={handleAnalyzeClick}
                      disabled={
                        analysis.isLoading ||
                        !analysis.textInput.trim() ||
                        backendError !== null
                      }
                      className={`w-full py-4 px-6 rounded-lg font-bold text-white transition flex items-center justify-center gap-2 ${
                        analysis.isLoading ||
                        !analysis.textInput.trim() ||
                        backendError !== null
                          ? "bg-slate-300 cursor-not-allowed"
                          : "bg-emerald-600 hover:bg-emerald-700 active:scale-95"
                      }`}
                    >
                      {analysis.isLoading ? (
                        <>
                          <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                          Analyzing...
                        </>
                      ) : (
                        <>
                          <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                          </svg>
                          Analyze My Status
                        </>
                      )}
                    </button>
                  </div>
                </div>

                {/* Info Section */}
                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-emerald-50 border border-emerald-200 rounded-lg p-4">
                    <h3 className="font-bold text-emerald-900 text-sm mb-2">🔍 What We Analyze</h3>
                    <ul className="text-xs text-emerald-800 space-y-1">
                      <li>• Emotional state detection</li>
                      <li>• Vocal biomarkers (fatigue, stability)</li>
                      <li>• Sedentary behavior patterns</li>
                      <li>• Burnout risk assessment</li>
                    </ul>
                  </div>

                  <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
                    <h3 className="font-bold text-blue-900 text-sm mb-2">🛡️ Your Privacy</h3>
                    <ul className="text-xs text-blue-800 space-y-1">
                      <li>• All data is encrypted</li>
                      <li>• Analysis happens locally</li>
                      <li>• No data is stored long-term</li>
                      <li>• Your insights are private</li>
                    </ul>
                  </div>
                </div>
              </div>
            )}

            {analysis.step === "loading" && (
              <div className="bg-white rounded-lg shadow-md p-12 text-center">
                <div className="inline-flex items-center justify-center w-16 h-16 mb-4 bg-emerald-100 rounded-full">
                  <div className="w-8 h-8 border-4 border-emerald-200 border-t-emerald-600 rounded-full animate-spin" />
                </div>
                <h3 className="text-2xl font-bold text-slate-900 mb-2">
                  Analyzing Your Status
                </h3>
                <p className="text-slate-600 mb-6">
                  We're processing your text and audio to understand your emotional wellbeing...
                </p>
                <div className="space-y-2 text-sm text-slate-600">
                  <div className="flex items-center gap-2">
                    <span>Emotion analysis</span>
                    <span className="flex-1 h-1 bg-emerald-500 rounded" />
                  </div>
                  <div className="flex items-center gap-2">
                    <span>Vocal processing</span>
                    <span className="flex-1 h-1 bg-blue-500 rounded" />
                  </div>
                  <div className="flex items-center gap-2">
                    <span>Burnout assessment</span>
                    <span className="flex-1 h-1 bg-amber-500 rounded" />
                  </div>
                </div>
              </div>
            )}

            {analysis.step === "results" && analysis.analysisResult && (
              <div className="space-y-6">
                {/* Emotional Insight */}
                {analysis.analysisResult.emotional_insights && (
                  <EmotionalInsight
                    insight={analysis.analysisResult.emotional_insights}
                  />
                )}

                {/* Burnout Risk */}
                {analysis.analysisResult.burnout_risk && (
                  <BurnoutRisk
                    burnoutRisk={analysis.analysisResult.burnout_risk}
                    sedentaryBurnoutData={
                      analysis.analysisResult.sedentary_burnout_correlation
                    }
                  />
                )}

                {/* Coping Exercise */}
                {analysis.analysisResult.personalized_coping_exercise && (
                  <CopingCard
                    copingExercise={
                      analysis.analysisResult.personalized_coping_exercise
                    }
                    isSedentary={
                      analysis.analysisResult.sedentary_burnout_correlation
                        ?.sedentary_score > 0.5
                    }
                  />
                )}

                {/* Escalation */}
                {analysis.analysisResult.escalation && (
                  <EscalationAlert escalation={analysis.analysisResult.escalation} />
                )}

                {/* New Analysis Button */}
                <button
                  onClick={analysis.startNewAnalysis}
                  className="w-full py-3 px-6 rounded-lg border-2 border-emerald-500 text-emerald-600 font-bold hover:bg-emerald-50 transition"
                >
                  Start New Check-In
                </button>
              </div>
            )}

            {analysis.step === "error" && (
              <div className="bg-red-50 border-2 border-red-300 rounded-lg p-8 text-center">
                <h3 className="text-2xl font-bold text-red-900 mb-2">Analysis Failed</h3>
                <p className="text-red-700 mb-4">{analysis.error}</p>
                <button
                  onClick={analysis.startNewAnalysis}
                  className="px-6 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition font-medium"
                >
                  Try Again
                </button>
              </div>
            )}
          </div>

          {/* Sidebar - Real-time Metrics */}
          <div className="col-span-1">
            <div className="sticky top-8 space-y-6">
              <h2 className="text-lg font-bold text-slate-900">Real-Time Metrics</h2>

              {/* Sedentary Timer - Always Visible */}
              <SedentaryTimer sessionDurationMinutes={0} />

              {/* Result Metrics - Only when results available */}
              {analysis.analysisResult && (
                <>
                  {/* Vitality Score */}
                  {analysis.analysisResult.vocal_biomarkers && (
                    <VitalityScore
                      vocalFatigueScore={
                        analysis.analysisResult.vocal_biomarkers
                          .vocal_fatigue_score
                      }
                      audioAnalysis={analysis.analysisResult}
                    />
                  )}

                  {/* Analysis Metadata */}
                  <div className="bg-white rounded-lg border border-slate-200 p-4">
                    <p className="text-xs font-medium text-slate-500 uppercase mb-3">
                      Analysis Details
                    </p>
                    <div className="space-y-2 text-xs text-slate-600">
                      <div className="flex justify-between">
                        <span>Analysis ID:</span>
                        <span className="font-mono text-slate-900">
                          {analysis.analysisResult.analysis_id?.slice(0, 8)}...
                        </span>
                      </div>
                      <div className="flex justify-between">
                        <span>Timestamp:</span>
                        <span>
                          {new Date(
                            analysis.analysisResult.timestamp
                          ).toLocaleTimeString()}
                        </span>
                      </div>
                    </div>
                  </div>
                </>
              )}

              {/* Info Card */}
              <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
                <p className="text-xs font-bold text-blue-900 mb-2">💡 About This Tool</p>
                <p className="text-xs text-blue-800 leading-relaxed">
                  This check-in uses AI to understand your emotional state and physical wellness.
                  It's not a replacement for professional mental health care.
                </p>
              </div>
            </div>
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="mt-16 border-t border-slate-200 bg-white py-8">
        <div className="max-w-7xl mx-auto px-6 text-center text-sm text-slate-600">
          <p>
            If you're experiencing a mental health crisis, please contact emergency services or
            the 988 Suicide & Crisis Lifeline.
          </p>
        </div>
      </footer>
    </div>
  );
};

export default Analysis;
