/**
 * CopingCard Component
 * Displays personalized coping exercises with visual guidance
 */

import React, { useState } from "react";

const CopingCard = ({ copingExercise, isSedentary = false }) => {
  const [isExpanded, setIsExpanded] = useState(false);
  const [currentStep, setCurrentStep] = useState(0);

  if (!copingExercise) return null;

  const {
    exercise_type,
    title,
    description,
    duration_seconds,
    instructions,
    intensity_level
  } = copingExercise;

  // Map exercise type to icon and color
  const exerciseMap = {
    movement: { icon: "🚶", color: "emerald", bg: "bg-emerald-50", border: "border-emerald-200" },
    breathing: { icon: "🫁", color: "blue", bg: "bg-blue-50", border: "border-blue-200" },
    meditation: { icon: "🧘", color: "purple", bg: "bg-purple-50", border: "border-purple-200" },
    grounding: { icon: "🌍", color: "amber", bg: "bg-amber-50", border: "border-amber-200" },
    stretching: { icon: "🤸", color: "orange", bg: "bg-orange-50", border: "border-orange-200" }
  };

  const exercise = exerciseMap[exercise_type?.toLowerCase()] || exerciseMap.movement;
  const stepsArray = Array.isArray(instructions) ? instructions : [instructions];
  const totalSteps = stepsArray.length;

  const formatDuration = (seconds) => {
    if (seconds < 60) return `${seconds}s`;
    const minutes = Math.floor(seconds / 60);
    return `${minutes}m`;
  };

  const getIntensityColor = (level) => {
    if (!level) return "slate";
    const colors = {
      mild: "green",
      moderate: "amber",
      high: "orange",
      intense: "red"
    };
    return colors[level.toLowerCase()] || "slate";
  };

  return (
    <div className={`${exercise.bg} border-2 ${exercise.border} rounded-lg p-6`}>
      {isSedentary && (
        <div className="bg-blue-100 border border-blue-300 rounded-lg p-3 mb-4">
          <p className="text-sm font-semibold text-blue-800">
            💡 Recommended: You've been sitting a while. Movement will help.
          </p>
        </div>
      )}

      <div className="flex items-start justify-between mb-4">
        <div className="flex-1">
          <div className="flex items-center gap-3 mb-2">
            <span className="text-4xl">{exercise.icon}</span>
            <div>
              <p className="text-xs font-medium text-slate-500 uppercase tracking-wide">
                {exercise_type}
              </p>
              <h3 className="text-xl font-bold text-slate-900">{title}</h3>
            </div>
          </div>

          <p className="text-sm text-slate-700 mt-2">{description}</p>

          <div className="flex gap-3 mt-3">
            <div className="flex items-center gap-1 text-xs text-slate-600">
              <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                <path d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-11a1 1 0 11-2 0 1 1 0 012 0zm-1 4a1 1 0 100 2h.01a1 1 0 100-2H10z" />
              </svg>
              <span>{formatDuration(duration_seconds)}</span>
            </div>

            {intensity_level && (
              <div className={`flex items-center gap-1 text-xs text-${getIntensityColor(intensity_level)}-600`}>
                <span className="inline-block">⚡</span>
                <span className="capitalize">{intensity_level}</span>
              </div>
            )}
          </div>
        </div>

        <button
          onClick={() => {
            setIsExpanded(!isExpanded);
            setCurrentStep(0);
          }}
          className="px-4 py-2 bg-white text-slate-700 rounded-lg border border-slate-200 hover:bg-slate-50 transition font-medium text-sm whitespace-nowrap ml-4"
        >
          {isExpanded ? "Hide" : "Start"}
        </button>
      </div>

      {/* Expanded Instructions */}
      {isExpanded && (
        <div className="mt-6 pt-4 border-t border-current border-opacity-20">
          <div className="bg-white rounded-lg p-4">
            <p className="text-sm font-bold text-slate-900 mb-4">
              Step {currentStep + 1} of {totalSteps}
            </p>

            {/* Progress Bar */}
            <div className="w-full h-2 bg-slate-200 rounded-full overflow-hidden mb-4">
              <div
                className={`h-full bg-${exercise.color}-500 transition-all duration-300`}
                style={{ width: `${((currentStep + 1) / totalSteps) * 100}%` }}
              />
            </div>

            {/* Step Content */}
            <div className="my-4">
              <div className="text-base text-slate-800 leading-relaxed whitespace-pre-wrap">
                {stepsArray[currentStep]}
              </div>
            </div>

            {/* Step Navigation */}
            <div className="flex gap-2 mt-4">
              <button
                onClick={() => setCurrentStep(Math.max(0, currentStep - 1))}
                disabled={currentStep === 0}
                className={`flex-1 py-2 rounded-lg font-medium text-sm transition ${
                  currentStep === 0
                    ? "bg-slate-100 text-slate-400 cursor-not-allowed"
                    : "bg-slate-200 text-slate-700 hover:bg-slate-300"
                }`}
              >
                Previous
              </button>

              {currentStep < totalSteps - 1 ? (
                <button
                  onClick={() => setCurrentStep(currentStep + 1)}
                  className={`flex-1 py-2 rounded-lg font-medium text-sm transition bg-${exercise.color}-500 text-white hover:bg-${exercise.color}-600`}
                >
                  Next
                </button>
              ) : (
                <button
                  onClick={() => {
                    setIsExpanded(false);
                    setCurrentStep(0);
                  }}
                  className={`flex-1 py-2 rounded-lg font-medium text-sm transition bg-${exercise.color}-500 text-white hover:bg-${exercise.color}-600`}
                >
                  Complete
                </button>
              )}
            </div>
          </div>

          {/* Tips */}
          <div className="mt-4 p-3 bg-white rounded border border-slate-200 text-xs text-slate-600">
            <p>
              <strong>Tip:</strong> Take your time with each step. The goal is mindfulness,
              not speed. Feel free to repeat any step that feels beneficial.
            </p>
          </div>
        </div>
      )}
    </div>
  );
};

export default CopingCard;
