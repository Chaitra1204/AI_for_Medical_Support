/**
 * TextReflection Component
 * Large text area for user to express their emotional state
 */

import React from "react";

const TextReflection = ({ value, onChange, placeholder, disabled = false }) => {
  const characterCount = value?.length || 0;
  const minCharacters = 10;
  const maxCharacters = 10000;
  const isValid = characterCount >= minCharacters;

  return (
    <div className="w-full">
      <label className="block text-sm font-medium text-slate-700 mb-2">
        How are you feeling today?
      </label>

      <p className="text-xs text-slate-500 mb-3">
        Share what's on your mind. Your thoughts are private and secure.
      </p>

      <textarea
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder={
          placeholder ||
          "Write about what you're experiencing... Start with how you're feeling physically and emotionally."
        }
        disabled={disabled}
        maxLength={maxCharacters}
        className={`
          w-full h-48 p-4 rounded-lg border-2 transition-all resize-none
          font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto'
          ${
            disabled
              ? "bg-slate-50 text-slate-400 border-slate-200"
              : "bg-white text-slate-900 border-slate-200 focus:border-emerald-500 focus:ring-2 focus:ring-emerald-100"
          }
        `}
      />

      <div className="flex justify-between items-center mt-2">
        <span
          className={`text-xs ${
            isValid ? "text-emerald-600" : "text-slate-400"
          }`}
        >
          {characterCount >= minCharacters
            ? `${characterCount} characters`
            : `${minCharacters - characterCount} more characters needed`}
        </span>

        <span className="text-xs text-slate-400">
          {maxCharacters - characterCount} remaining
        </span>
      </div>

      {!isValid && characterCount > 0 && (
        <p className="text-xs text-amber-600 mt-2">
          Please share more details to help us understand your situation better.
        </p>
      )}
    </div>
  );
};

export default TextReflection;
