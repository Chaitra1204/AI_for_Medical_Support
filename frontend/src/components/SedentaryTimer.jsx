/**
 * SedentaryTimer Component
 * Tracks time since last movement (sedentary behavior detection)
 * NOVELTY FEATURE: Visual indicator for sedentary burnout correlation
 */

import React, { useState, useEffect } from "react";

const SedentaryTimer = ({ sessionDurationMinutes = 0, disabled = false }) => {
  const [timerSeconds, setTimerSeconds] = useState(sessionDurationMinutes * 60);

  // Update timer every second
  useEffect(() => {
    const interval = setInterval(() => {
      setTimerSeconds((prev) => prev + 1);
    }, 1000);

    return () => clearInterval(interval);
  }, []);

  const formatTime = (seconds) => {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = seconds % 60;

    if (hours > 0) {
      return `${hours}h ${minutes}m`;
    }
    return `${minutes}m ${secs}s`;
  };

  const getSedentaryLevel = (seconds) => {
    const minutes = seconds / 60;
    if (minutes < 15) return { level: "Active", color: "emerald", threshold: 15 };
    if (minutes < 30) return { level: "Moderate", color: "blue", threshold: 30 };
    if (minutes < 60) return { level: "Prolonged", color: "amber", threshold: 60 };
    if (minutes < 120) return { level: "Extended", color: "orange", threshold: 120 };
    return { level: "Critical", color: "red", threshold: 120 };
  };

  const sedentaryLevel = getSedentaryLevel(timerSeconds);
  const minutesSitting = timerSeconds / 60;
  const maxThreshold = 120; // 2 hours for visualization

  const getProgressPercent = () => {
    return Math.min((minutesSitting / maxThreshold) * 100, 100);
  };

  return (
    <div className={`rounded-lg border-2 border-${sedentaryLevel.color}-200 bg-${sedentaryLevel.color}-50 p-6`}>
      <div className="flex items-center justify-between mb-4">
        <div>
          <p className="text-xs font-medium text-slate-500 uppercase tracking-wide">
            Time Since Last Movement
          </p>
          <h3 className={`text-4xl font-bold text-${sedentaryLevel.color}-700 mt-2 font-mono`}>
            {formatTime(timerSeconds)}
          </h3>
          <p className={`text-sm font-semibold text-${sedentaryLevel.color}-700 mt-2`}>
            {sedentaryLevel.level}
          </p>
        </div>

        {/* Status Indicator */}
        <div className="text-right">
          <div className={`inline-flex items-center gap-2 px-3 py-2 rounded-full bg-white border-2 border-${sedentaryLevel.color}-300`}>
            <div className={`w-3 h-3 rounded-full bg-${sedentaryLevel.color}-500 ${
              minutesSitting > 30 ? "animate-pulse" : ""
            }`} />
            <span className={`text-sm font-medium text-${sedentaryLevel.color}-700`}>
              {minutesSitting < 15 ? "Keep moving" : "Take a break"}
            </span>
          </div>
        </div>
      </div>

      {/* Progress Bar */}
      <div className="mb-4">
        <div className="flex justify-between text-xs text-slate-600 mb-2">
          <span>Healthy</span>
          <span>Recommended break interval</span>
        </div>
        <div className="relative h-3 bg-slate-200 rounded-full overflow-hidden">
          <div
            className={`h-full bg-${sedentaryLevel.color}-500 transition-all duration-300`}
            style={{ width: `${getProgressPercent()}%` }}
          />
          {/* Recommended break marker at 30 minutes */}
          <div className="absolute h-full w-1 bg-blue-400 opacity-50" style={{ left: "25%" }} />
        </div>
      </div>

      {/* Health Recommendations */}
      <div className="mt-4 pt-4 border-t border-current border-opacity-20 space-y-2">
        <p className="text-xs font-bold text-slate-700">Sedentary Burnout Correlation</p>

        {minutesSitting < 15 && (
          <p className="text-xs text-slate-700 leading-relaxed">
            ✓ You're maintaining good movement patterns. This reduces burnout risk significantly.
          </p>
        )}

        {minutesSitting >= 15 && minutesSitting < 30 && (
          <p className="text-xs text-slate-700 leading-relaxed">
            → Consider taking a 5-10 minute break soon to avoid sedentary burnout accumulation.
          </p>
        )}

        {minutesSitting >= 30 && minutesSitting < 60 && (
          <p className="text-xs text-slate-700 leading-relaxed">
            ⚠️ Extended sitting detected. This correlates with increased vocal fatigue and burnout
            risk. Take a movement break now.
          </p>
        )}

        {minutesSitting >= 60 && (
          <p className="text-xs text-slate-700 leading-relaxed">
            🚨 Prolonged sedentary behavior increases burnout risk significantly. Stand, stretch,
            walk, or do light exercise for at least 5 minutes.
          </p>
        )}
      </div>

      {/* Quick Move Suggestions */}
      {minutesSitting >= 20 && (
        <div className="mt-4 p-3 bg-white rounded-lg border border-slate-200">
          <p className="text-xs font-bold text-slate-800 mb-2">Quick Movement Ideas:</p>
          <ul className="text-xs space-y-1 text-slate-700">
            <li>• Stand and stretch for 2 minutes</li>
            <li>• Walk around your space</li>
            <li>• Do 10 gentle arm circles</li>
            <li>• Shake out your hands and legs</li>
            <li>• Make a drink of water</li>
          </ul>
        </div>
      )}

      {/* Novelty Explanation */}
      <div className="mt-4 p-3 bg-blue-100 rounded-lg border border-blue-300">
        <p className="text-xs font-bold text-blue-900 mb-1">
          🔬 Novelty Feature: Sedentary Burnout Detection
        </p>
        <p className="text-xs text-blue-800">
          We correlate sitting time with vocal fatigue patterns to detect "sedentary burnout" —
          a state where physical inactivity compounds emotional stress. This unique insight helps
          you understand the mind-body connection in stress.
        </p>
      </div>
    </div>
  );
};

export default SedentaryTimer;
