/**
 * BurnoutRisk Component
 * Displays burnout risk assessment with sedentary burnout correlation
 */

import React from "react";

const BurnoutRisk = ({ burnoutRisk, sedentaryBurnoutData }) => {
  if (!burnoutRisk) return null;

  const { percentage, risk_level } = burnoutRisk;
  const riskPercent = Math.round(percentage * 100);

  // Map risk levels to colors
  const riskColorMap = {
    LOW: { color: "emerald", bg: "bg-emerald-50", border: "border-emerald-200", icon: "✓" },
    MODERATE: {
      color: "amber",
      bg: "bg-amber-50",
      border: "border-amber-200",
      icon: "⚠"
    },
    HIGH: { color: "orange", bg: "bg-orange-50", border: "border-orange-200", icon: "!" },
    CRITICAL: { color: "red", bg: "bg-red-100", border: "border-red-400", icon: "🔴" }
  };

  const riskInfo = riskColorMap[risk_level] || riskColorMap.MODERATE;

  return (
    <div className={`${riskInfo.bg} border-2 ${riskInfo.border} rounded-lg p-6`}>
      <div className="flex items-start justify-between mb-4">
        <div>
          <p className="text-xs font-medium text-slate-500 uppercase tracking-wide mb-2">
            Burnout Risk Index
          </p>
          <div className="flex items-center gap-3">
            <span className="text-4xl">{riskInfo.icon}</span>
            <div>
              <h3 className="text-2xl font-bold text-slate-900">{riskPercent}%</h3>
              <p className={`text-sm font-semibold text-${riskInfo.color}-700`}>
                {risk_level}
              </p>
            </div>
          </div>
        </div>

        {/* Risk Meter */}
        <div className="flex-1 ml-6">
          <div className="relative h-3 bg-slate-200 rounded-full overflow-hidden">
            <div
              className={`h-full bg-${riskInfo.color}-500 transition-all duration-300`}
              style={{ width: `${riskPercent}%` }}
            />
          </div>
          <div className="flex justify-between text-xs text-slate-500 mt-2">
            <span>Low</span>
            <span>Critical</span>
          </div>
        </div>
      </div>

      {/* Sedentary Burnout Correlation (if available) */}
      {sedentaryBurnoutData && (
        <div className="mt-6 pt-4 border-t border-current border-opacity-20">
          <p className="text-xs font-medium text-slate-600 mb-3">
            Sedentary Burnout Analysis
          </p>

          <div className="space-y-3">
            {sedentaryBurnoutData.sedentary_score !== undefined && (
              <div>
                <div className="flex justify-between items-center mb-1">
                  <span className="text-xs font-medium text-slate-700">
                    Sedentary Behavior Score
                  </span>
                  <span className="text-xs font-bold text-slate-900">
                    {Math.round(sedentaryBurnoutData.sedentary_score * 100)}%
                  </span>
                </div>
                <div className="h-2 bg-slate-200 rounded-full overflow-hidden">
                  <div
                    className="h-full bg-blue-500"
                    style={{ width: `${sedentaryBurnoutData.sedentary_score * 100}%` }}
                  />
                </div>
              </div>
            )}

            {sedentaryBurnoutData.sedentary_burnout_index !== undefined && (
              <div className="bg-white rounded-lg p-3 mt-3">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-xs font-bold text-slate-800">
                    Sedentary Burnout Index
                  </span>
                  <span className="text-sm font-bold text-slate-900">
                    {sedentaryBurnoutData.sedentary_burnout_index.toFixed(2)}
                  </span>
                </div>
                <p className="text-xs text-slate-600">
                  {sedentaryBurnoutData.burnout_interpretation}
                </p>
              </div>
            )}

            {sedentaryBurnoutData.categories && 
            sedentaryBurnoutData.categories.length > 0 && (
              <div className="mt-3">
                <p className="text-xs font-medium text-slate-600 mb-2">
                  Detected Patterns:
                </p>
                <div className="flex flex-wrap gap-2">
                  {sedentaryBurnoutData.categories.map((category, idx) => (
                    <span
                      key={idx}
                      className="px-2 py-1 bg-white rounded text-xs font-medium text-slate-700 border border-slate-200"
                    >
                      {category}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Risk Interpretation */}
      <div className="mt-4 p-3 bg-white rounded border border-current border-opacity-20 text-xs text-slate-700">
        {riskPercent >= 70 && (
          <p>
            <strong>Consider taking action:</strong> You're showing signs of significant
            burnout risk. Taking breaks, moving around, and seeking support can help.
          </p>
        )}
        {riskPercent >= 40 && riskPercent < 70 && (
          <p>
            <strong>Important to monitor:</strong> You're experiencing moderate burnout
            risk. Small lifestyle adjustments and regular breaks can make a difference.
          </p>
        )}
        {riskPercent < 40 && (
          <p>
            <strong>Good news:</strong> Your burnout risk is currently low. Keep up with
            self-care and regular movement breaks.
          </p>
        )}
      </div>
    </div>
  );
};

export default BurnoutRisk;
