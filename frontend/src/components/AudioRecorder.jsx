/**
 * AudioRecorder Component
 * Captures user voice with visual feedback
 * Includes recording, playback, and re-record functionality
 */

import React, { useRef } from "react";
import { useAudio } from "../hooks/useAudio";

const AudioRecorder = ({ onAudioCaptured, disabled = false }) => {
  const {
    isRecording,
    audioBlob,
    error,
    duration,
    startRecording,
    stopRecording,
    cancelRecording,
    clearAudio,
    hasAudio
  } = useAudio();

  const audioPlaybackRef = useRef(null);

  const formatDuration = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, "0")}`;
  };

  const handleStopRecording = async () => {
    stopRecording();

    // Wait for blob to be created
    setTimeout(() => {
      if (audioBlob && onAudioCaptured) {
        onAudioCaptured(audioBlob);
      }
    }, 100);
  };

  const handlePlayAudio = () => {
    if (audioBlob && audioPlaybackRef.current) {
      const url = URL.createObjectURL(audioBlob);
      audioPlaybackRef.current.src = url;
      audioPlaybackRef.current.play();
    }
  };

  return (
    <div className="w-full">
      <label className="block text-sm font-medium text-slate-700 mb-2">
        Voice Insight <span className="text-slate-400 text-xs">(optional)</span>
      </label>

      <p className="text-xs text-slate-500 mb-4">
        Share your thoughts with your voice. We analyze vocal patterns to better
        understand your wellbeing.
      </p>

      {error && (
        <div className="bg-red-50 border border-red-200 rounded-lg p-3 mb-4">
          <p className="text-sm text-red-700">{error}</p>
        </div>
      )}

      {/* Recording State */}
      {isRecording ? (
        <div className="flex flex-col items-center gap-4 p-6 bg-gradient-to-br from-emerald-50 to-emerald-100 rounded-lg border border-emerald-200">
          {/* Pulsing Indicator */}
          <div className="flex items-center justify-center gap-3">
            <div className="relative w-4 h-4">
              <div className="absolute inset-0 bg-red-500 rounded-full animate-pulse"></div>
              <div className="absolute inset-1 bg-red-600 rounded-full"></div>
            </div>
            <span className="text-sm font-medium text-slate-700">Recording...</span>
          </div>

          {/* Duration Display */}
          <div className="text-3xl font-mono font-bold text-emerald-700">
            {formatDuration(duration)}
          </div>

          {/* Controls */}
          <div className="flex gap-3">
            <button
              onClick={cancelRecording}
              className="px-4 py-2 bg-white text-slate-600 rounded-lg border border-slate-200 hover:bg-slate-50 transition font-medium text-sm"
            >
              Cancel
            </button>
            <button
              onClick={handleStopRecording}
              className="px-4 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition font-medium text-sm"
            >
              Stop Recording
            </button>
          </div>

          <p className="text-xs text-slate-600">
            Max 2 minutes • Speak naturally and clearly
          </p>
        </div>
      ) : hasAudio ? (
        /* Playback State */
        <div className="flex flex-col gap-3 p-4 bg-blue-50 rounded-lg border border-blue-200">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3 flex-1">
              <div className="w-10 h-10 bg-blue-500 rounded-full flex items-center justify-center">
                <svg
                  className="w-5 h-5 text-white"
                  fill="currentColor"
                  viewBox="0 0 20 20"
                >
                  <path d="M6.3 2.841A1.5 1.5 0 004 4.11V15.89a1.5 1.5 0 002.3 1.269l9.344-5.89a1.5 1.5 0 000-2.538L6.3 2.84z" />
                </svg>
              </div>
              <div>
                <p className="text-sm font-medium text-slate-900">
                  Voice recording captured
                </p>
                <p className="text-xs text-slate-600">
                  {formatDuration(duration)} recorded
                </p>
              </div>
            </div>
            <button
              onClick={handlePlayAudio}
              className="px-3 py-1 bg-blue-500 text-white rounded text-xs hover:bg-blue-600 transition"
            >
              Preview
            </button>
          </div>

          <audio
            ref={audioPlaybackRef}
            className="w-full h-8"
            controls
            onEnded={() => {}}
          />

          <button
            onClick={clearAudio}
            className="py-2 bg-white text-slate-600 rounded-lg border border-slate-200 hover:bg-slate-50 transition font-medium text-sm"
          >
            Record Again
          </button>
        </div>
      ) : (
        /* Initial State - Record Button */
        <button
          onClick={startRecording}
          disabled={disabled}
          className={`
            w-full py-4 px-6 rounded-lg border-2 transition font-medium text-sm
            flex items-center justify-center gap-2
            ${
              disabled
                ? "bg-slate-50 border-slate-200 text-slate-400 cursor-not-allowed"
                : "bg-white border-emerald-300 text-emerald-700 hover:bg-emerald-50 hover:border-emerald-400"
            }
          `}
        >
          <svg
            className="w-5 h-5"
            fill="currentColor"
            viewBox="0 0 20 20"
          >
            <path d="M8 16.5a6 6 0 01-6-6V9a6 6 0 0112 0v1.5a6 6 0 01-6 6zM9 5a1 1 0 11-2 0 1 1 0 012 0z" />
          </svg>
          Start Voice Recording
        </button>
      )}
    </div>
  );
};

export default AudioRecorder;
