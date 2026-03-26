/**
 * EscalationAlert Component
 * Displays crisis warnings and professional resources
 */

import React, { useState } from "react";

const EscalationAlert = ({ escalation }) => {
  const [showResources, setShowResources] = useState(true);

  if (!escalation) return null;

  const { route, is_crisis, summary, professional_resources } = escalation;

  // Map routes to configurations
  const routeConfigMap = {
    green: {
      color: "emerald",
      bg: "bg-emerald-50",
      border: "border-emerald-300",
      icon: "✓",
      title: "You're Doing Well",
      description: "Keep supporting your mental health with self-care practices."
    },
    yellow: {
      color: "amber",
      bg: "bg-amber-50",
      border: "border-amber-300",
      icon: "⚠",
      title: "Check-In Recommended",
      description: "Consider reaching out to a trusted person or mental health professional."
    },
    red: {
      color: "red",
      bg: "bg-red-100",
      border: "border-red-400",
      icon: "🚨",
      title: "Crisis Support Needed",
      description: "Please reach out to a mental health professional or crisis service immediately."
    }
  };

  const config = routeConfigMap[route?.toLowerCase()] || routeConfigMap.green;

  return (
    <div className={`${config.bg} border-2 ${config.border} rounded-lg overflow-hidden`}>
      {/* Header */}
      <div className="p-6">
        <div className="flex items-start gap-4">
          <span className="text-4xl">{config.icon}</span>
          <div className="flex-1">
            <h3 className={`text-xl font-bold text-${config.color}-900`}>
              {config.title}
            </h3>
            <p className={`text-sm text-${config.color}-700 mt-1`}>
              {config.description}
            </p>
            {summary && (
              <p className={`text-sm mt-3 text-${config.color}-800 leading-relaxed`}>
                {summary}
              </p>
            )}
          </div>
        </div>

        {is_crisis && (
          <div className="mt-4 p-3 bg-red-200 border border-red-400 rounded-lg">
            <p className="text-sm font-bold text-red-900">
              🚨 If you're in immediate danger, call emergency services (911).
            </p>
          </div>
        )}
      </div>

      {/* Professional Resources */}
      {professional_resources && professional_resources.length > 0 && (
        <div className="border-t border-current border-opacity-20">
          <button
            onClick={() => setShowResources(!showResources)}
            className={`w-full px-6 py-3 flex items-center justify-between hover:bg-black hover:bg-opacity-5 transition font-medium text-sm text-${config.color}-900`}
          >
            <span>{showResources ? "Hide" : "Show"} Resources</span>
            <span>{showResources ? "▼" : "▶"}</span>
          </button>

          {showResources && (
            <div className="px-6 py-4 space-y-3 bg-white bg-opacity-50">
              {professional_resources.map((resource, idx) => (
                <div
                  key={idx}
                  className="p-3 bg-white rounded-lg border border-slate-200 hover:border-slate-300 transition"
                >
                  <h4 className="font-bold text-slate-900">{resource.name}</h4>
                  {resource.phone && (
                    <p className="text-sm text-slate-600 mt-1">
                      <span className="font-medium">📞</span> {resource.phone}
                    </p>
                  )}
                  {resource.url && (
                    <a
                      href={resource.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className={`text-sm font-medium text-${config.color}-600 hover:underline mt-1 inline-block`}
                    >
                      Visit Website →
                    </a>
                  )}
                  {resource.description && (
                    <p className="text-xs text-slate-600 mt-2">{resource.description}</p>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* General Support Tips */}
      <div className="px-6 py-4 bg-white bg-opacity-50 border-t border-current border-opacity-20">
        <p className="text-xs font-medium text-slate-600 mb-2">
          <strong>Supporting yourself:</strong>
        </p>
        <ul className="text-xs text-slate-600 space-y-1">
          <li>✓ Take breaks from work and screens</li>
          <li>✓ Move your body regularly</li>
          <li>✓ Connect with people you trust</li>
          <li>✓ Practice self-compassion</li>
          <li>✓ Reach out for professional help when needed</li>
        </ul>
      </div>
    </div>
  );
};

export default EscalationAlert;
