/**
 * VitalityScore Component
 * Displays vocal fatigue as a gauge (0-100%)
 * Maps to user vitality/energy level
 */

import React from "react";

const VitalityScore = ({ vocalFatigueScore, audioAnalysis }) => {
  if (vocalFatigueScore === null || vocalFatigueScore === undefined) {
    return null;
  }

  // Convert fatigue to vitality (inverse)
  const vitalityPercent = Math.round((1 - vocalFatigueScore) * 100);
  const fatiguePercent = Math.round(vocalFatigueScore * 100);

  // Determine vitality level
  const getVitalityLevel = (score) => {
    if (score >= 75) return { label: "Energized", color: "emerald" };
    if (score >= 50) return { label: "Stable", color: "blue" };
    if (score >= 25) return { label: "Fatigued", color: "amber" };
    return { label: "Exhausted", color: "red" };
  };

  const vitality = getVitalityLevel(vitalityPercent);

  const getColorClass = (color, type = "text") => {
    const colors = {
      emerald: { text: "text-emerald-600", bg: "bg-emerald-500" },
      blue: { text: "text-blue-600", bg: "bg-blue-500" },
      amber: { text: "text-amber-600", bg: "bg-amber-500" },
      red: { text: "text-red-600", bg: "bg-red-500" }
    };
    return colors[color][type];
  };

  return (
    <div className="bg-white rounded-lg border border-slate-200 p-6">
      <p className="text-xs font-medium text-slate-500 uppercase tracking-wide mb-4">
        Vocal Vitality
      </p>

      <div className="flex items-center justify-between mb-6">
        <div>
          <h3 className={`text-3xl font-bold ${getColorClass(vitality.color)}`}>
            {vitalityPercent}%
          </h3>
          <p className={`text-sm font-semibold ${getColorClass(vitality.color)} mt-1`}>
            {vitality.label}
          </p>
          <p className="text-xs text-slate-500 mt-2">
            Vocal fatigue: {fatiguePercent}%
          </p>
        </div>

        {/* Circular Gauge */}
        <div className="relative w-32 h-32">
          <svg className="w-full h-full transform -rotate-90" viewBox="0 0 120 120">
            {/* Background circle */}
            <circle
              cx="60"
              cy="60"
              r="50"
              fill="none"
              stroke="currentColor"
              strokeWidth="8"
              className="text-slate-200"
            />
            {/* Vitality arc */}
            <circle
              cx="60"
              cy="60"
              r="50"
              fill="none"
              stroke="currentColor"
              strokeWidth="8"
              className={getColorClass(vitality.color, "text")}
              strokeDasharray={`${(vitalityPercent / 100) * 314.16} 314.16`}
              strokeLinecap="round"
            />
          </svg>
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="text-center">
              <div className="text-2xl font-bold text-slate-900">
                {vitalityPercent}
              </div>
              <div className="text-xs font-medium text-slate-600">%</div>
            </div>
          </div>
        </div>
      </div>

      {/* Biomarkers if available */}
      {audioAnalysis && audioAnalysis.vocal_biomarkers && (
        <div className="mt-6 pt-4 border-t border-slate-100">
          <p className="text-xs font-medium text-slate-600 mb-3">Voice Analysis</p>
          <div className="space-y-2 text-xs">
            {audioAnalysis.vocal_biomarkers.pitch_stability && (
              <div className="flex justify-between">
                <span className="text-slate-600">Pitch Stability:</span>
                <span className="font-medium text-slate-900">
                  {Math.round(audioAnalysis.vocal_biomarkers.pitch_stability * 100)}%
                </span>
              </div>
            )}
            {audioAnalysis.vocal_biomarkers.energy_decline_percent && (
              <div className="flex justify-between">
                <span className="text-slate-600">Energy Decline:</span>
                <span className="font-medium text-slate-900">
                  {Math.round(audioAnalysis.vocal_biomarkers.energy_decline_percent)}%
                </span>
              </div>
            )}
            {audioAnalysis.vocal_biomarkers.voice_quality && (
              <div className="flex justify-between">
                <span className="text-slate-600">Voice Quality:</span>
                <span className="font-medium text-slate-900">
                  {audioAnalysis.vocal_biomarkers.voice_quality}
                </span>
              </div>
            )}
          </div>
        </div>
      )}

      <div className="mt-4 p-3 bg-slate-50 rounded text-xs text-slate-600">
        <p>
          High vitality suggests good vocal health and energy levels. Low vitality
          may indicate physical or emotional strain.
        </p>
      </div>
    </div>
  );
};

export default VitalityScore;
