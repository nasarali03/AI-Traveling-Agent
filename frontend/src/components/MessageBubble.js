import React from "react";

const MessageBubble = ({ message }) => {
  const formatTime = (timestamp) => {
    return new Date(timestamp).toLocaleTimeString([], {
      hour: "2-digit",
      minute: "2-digit",
    });
  };

  const formatContent = (content) => {
    // Check if content is JSON-like
    if (
      content.includes("```json") ||
      (content.includes("{") && content.includes("}"))
    ) {
      try {
        // Extract JSON from markdown code blocks
        const jsonMatch = content.match(/```json\s*([\s\S]*?)\s*```/);
        if (jsonMatch) {
          const jsonStr = jsonMatch[1];
          const parsed = JSON.parse(jsonStr);
          return formatStructuredData(parsed);
        }
      } catch (e) {
        // If parsing fails, return original content
        return content;
      }
    }
    return content;
  };

  const formatStructuredData = (data) => {
    if (data.grounding_information) {
      const info = data.grounding_information;
      return (
        <div className="space-y-3">
          <div className="bg-blue-50 p-3 rounded-lg border border-blue-200">
            <h4 className="font-semibold text-blue-900 mb-2">
              Travel Plan Analysis
            </h4>
            <div className="space-y-2 text-sm">
              {info.destination && info.destination.length > 0 && (
                <div>
                  <span className="font-medium text-blue-800">
                    Destination:
                  </span>
                  <span className="ml-2 text-blue-700">
                    {info.destination.join(", ")}
                  </span>
                </div>
              )}
              {info.travel_dates && (
                <div>
                  <span className="font-medium text-blue-800">Duration:</span>
                  <span className="ml-2 text-blue-700">
                    {info.travel_dates.duration}
                  </span>
                </div>
              )}
              {info.travel_preferences &&
                info.travel_preferences.length > 0 && (
                  <div>
                    <span className="font-medium text-blue-800">
                      Preferences:
                    </span>
                    <span className="ml-2 text-blue-700">
                      {info.travel_preferences.join(", ")}
                    </span>
                  </div>
                )}
              {info.type_of_travel && info.type_of_travel.length > 0 && (
                <div>
                  <span className="font-medium text-blue-800">
                    Travel Type:
                  </span>
                  <span className="ml-2 text-blue-700">
                    {info.type_of_travel.join(", ")}
                  </span>
                </div>
              )}
            </div>
          </div>
          {data.recommendations && (
            <div className="bg-green-50 p-3 rounded-lg border border-green-200">
              <h4 className="font-semibold text-green-900 mb-2">
                Recommendations
              </h4>
              <div className="text-sm text-green-800">
                {typeof data.recommendations === "string"
                  ? data.recommendations
                  : JSON.stringify(data.recommendations)}
              </div>
            </div>
          )}
        </div>
      );
    }
    return JSON.stringify(data, null, 2);
  };

  const getMessageIcon = (type) => {
    switch (type) {
      case "user":
        return (
          <div className="w-8 h-8 bg-primary rounded-full flex items-center justify-center">
            <svg
              className="w-4 h-4 text-white"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"
              />
            </svg>
          </div>
        );
      case "ai":
        return (
          <div className="w-8 h-8 bg-gradient-to-br from-primary to-accent rounded-full flex items-center justify-center">
            <svg
              className="w-4 h-4 text-white"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"
              />
            </svg>
          </div>
        );
      case "error":
        return (
          <div className="w-8 h-8 bg-red-500 rounded-full flex items-center justify-center">
            <svg
              className="w-4 h-4 text-white"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
              />
            </svg>
          </div>
        );
      default:
        return null;
    }
  };

  const getBubbleStyles = (type) => {
    switch (type) {
      case "user":
        return "bg-primary text-white ml-auto max-w-xs lg:max-w-md";
      case "ai":
        return "bg-gray-100 text-gray-900 mr-auto max-w-xs lg:max-w-2xl";
      case "error":
        return "bg-red-50 text-red-800 mr-auto max-w-xs lg:max-w-md border border-red-200";
      default:
        return "bg-gray-100 text-gray-900 mr-auto max-w-xs lg:max-w-md";
    }
  };

  return (
    <div
      className={`flex items-start space-x-3 ${
        message.type === "user" ? "flex-row-reverse space-x-reverse" : ""
      }`}
    >
      {getMessageIcon(message.type)}

      <div className={`flex-1 ${message.type === "user" ? "text-right" : ""}`}>
        <div
          className={`inline-block px-4 py-3 rounded-2xl ${getBubbleStyles(
            message.type
          )} animate-slide-up`}
        >
          <div className="whitespace-pre-wrap text-sm leading-relaxed">
            {formatContent(message.content)}
          </div>
        </div>

        <div
          className={`text-xs text-gray-500 mt-1 ${
            message.type === "user" ? "text-right" : ""
          }`}
        >
          {formatTime(message.timestamp)}
        </div>
      </div>
    </div>
  );
};

export default MessageBubble;
