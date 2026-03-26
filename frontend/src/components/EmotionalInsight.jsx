/**
 * EmotionalInsight Component
 * Displays primary emotion with confidence level
 */

import React from "react";

const EmotionalInsight = ({ insight }) => {
  if (!insight) return null;

  const {
    primary_emotion,
    confidence,
    context,
    is_crisis,
    escalation_required
  } = insight;

  // Map emotions to colors and icons
  const emotionMap = {
    anxiety: { color: "amber", icon: "⚡", bg: "bg-amber-50", border: "border-amber-200" },
    depression: { color: "slate", icon: "☁️", bg: "bg-slate-50", border: "border-slate-200" },
    stress: { color: "orange", icon: "🔥", bg: "bg-orange-50", border: "border-orange-200" },
    burnout: { color: "red", icon: "🔴", bg: "bg-red-50", border: "border-red-200" },
    crisis: { color: "red", icon: "🚨", bg: "bg-red-100", border: "border-red-400" },
    anger: { color: "red", icon: "😠", bg: "bg-red-50", border: "border-red-200" },
    fear: { color: "purple", icon: "😰", bg: "bg-purple-50", border: "border-purple-200" },
    sadness: { color: "blue", icon: "😢", bg: "bg-blue-50", border: "border-blue-200" },
    content: { color: "emerald", icon: "😊", bg: "bg-emerald-50", border: "border-emerald-200" },
    neutral: { color: "slate", icon: "😐", bg: "bg-slate-50", border: "border-slate-200" }
  };

  const emotion = emotionMap[primary_emotion?.toLowerCase()] || emotionMap.neutral;
  const confidencePercent = Math.round((confidence || 0) * 100);

  return (
    <div className={`${emotion.bg} border border-2 ${emotion.border} rounded-lg p-6`}>
      {is_crisis && (
        <div className="bg-red-100 border border-red-300 rounded-lg p-3 mb-4">
          <p className="text-sm font-semibold text-red-800">
            ⚠️ We notice signs of crisis. Please reach out for support.
          </p>
        </div>
      )}

      <div className="flex items-start justify-between mb-4">
        <div>
          <p className="text-xs font-medium text-slate-500 uppercase tracking-wide mb-1">
            Emotional State
          </p>
          <div className="flex items-center gap-3">
            <span className="text-4xl">{emotion.icon}</span>
            <div>
              <h3 className="text-3xl font-bold text-slate-900 capitalize">
                {primary_emotion}
              </h3>
              <p className="text-sm text-slate-600">
                Confidence: {confidencePercent}%
              </p>
            </div>
          </div>
        </div>

        {/* Confidence Ring */}
        <div className="flex flex-col items-center">
          <div className="relative w-20 h-20">
            <svg className="w-full h-full" viewBox="0 0 100 100">
              {/* Background circle */}
              <circle
                cx="50"
                cy="50"
                r="45"
                fill="none"
                stroke="currentColor"
                strokeWidth="3"
                className="text-slate-200"
              />
              {/* Progress circle */}
              <circle
                cx="50"
                cy="50"
                r="45"
                fill="none"
                stroke="currentColor"
                strokeWidth="3"
                className={`text-${emotion.color}-500`}
                strokeDasharray={`${(confidencePercent / 100) * 282.6} 282.6`}
                strokeDashoffset="0"
                transform="rotate(-90 50 50)"
              />
            </svg>
            <div className="absolute inset-0 flex items-center justify-center">
              <span className="text-xs font-bold text-slate-900">
                {confidencePercent}%
              </span>
            </div>
          </div>
        </div>
      </div>

      {context && (
        <div className="mt-4 p-3 bg-white rounded border border-slate-100">
          <p className="text-sm text-slate-700">{context}</p>
        </div>
      )}

      {escalation_required && (
        <div className="mt-4 pt-4 border-t border-slate-200">
          <p className="text-xs font-medium text-slate-600">
            This analysis suggests professional support may be helpful.
          </p>
        </div>
      )}
    </div>
  );
};

export default EmotionalInsight;
