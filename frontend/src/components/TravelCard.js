import React from "react";

const TravelCard = ({ travelData }) => {
  if (!travelData) {
    return (
      <div className="bg-card rounded-xl shadow-lg p-6">
        <div className="text-center">
          <div className="w-16 h-16 bg-gradient-to-br from-primary to-accent rounded-full flex items-center justify-center mx-auto mb-4">
            <svg
              className="w-8 h-8 text-white"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
              />
            </svg>
          </div>
          <h3 className="text-lg font-semibold text-secondary mb-2">
            Travel Information
          </h3>
          <p className="text-gray-600 text-sm">
            Start a conversation to see your travel details here
          </p>
        </div>
      </div>
    );
  }

  const extractTravelInfo = (analysis) => {
    // Try to parse structured data first
    try {
      if (typeof analysis === "string" && analysis.includes("{")) {
        const jsonMatch = analysis.match(/```json\s*([\s\S]*?)\s*```/);
        if (jsonMatch) {
          const parsed = JSON.parse(jsonMatch[1]);
          if (parsed.grounding_information) {
            const info = parsed.grounding_information;
            return {
              destinations: info.destination || [],
              dates: info.travel_dates?.duration || null,
              travelers: info.number_of_travelers || null,
              budget: info.budget_range || null,
              preferences: info.travel_preferences || [],
              travelType: info.type_of_travel || [],
              requirements: info.specific_requirements_or_constraints || null,
            };
          }
        }
      }
    } catch (e) {
      // Fall back to simple keyword extraction
    }

    // Fallback to simple keyword extraction
    const info = {
      destinations: [],
      dates: null,
      travelers: null,
      budget: null,
      preferences: [],
      travelType: [],
      requirements: null,
    };

    // Simple keyword extraction (in production, use more sophisticated NLP)
    if (analysis.toLowerCase().includes("japan"))
      info.destinations.push("Japan");
    if (analysis.toLowerCase().includes("europe"))
      info.destinations.push("Europe");
    if (analysis.toLowerCase().includes("asia")) info.destinations.push("Asia");
    if (analysis.toLowerCase().includes("family"))
      info.preferences.push("Family-friendly");
    if (analysis.toLowerCase().includes("budget"))
      info.preferences.push("Budget travel");
    if (analysis.toLowerCase().includes("luxury"))
      info.preferences.push("Luxury");

    return info;
  };

  const travelInfo = extractTravelInfo(travelData.analysis || "");

  return (
    <div className="bg-card rounded-xl shadow-lg p-6 animate-fade-in">
      <div className="flex items-center space-x-3 mb-6">
        <div className="w-10 h-10 bg-gradient-to-br from-primary to-accent rounded-lg flex items-center justify-center">
          <svg
            className="w-5 h-5 text-white"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
            />
          </svg>
        </div>
        <div>
          <h3 className="text-lg font-semibold text-secondary">
            Travel Details
          </h3>
          <p className="text-sm text-gray-600">Extracted from your query</p>
        </div>
      </div>

      <div className="space-y-4">
        {/* Destinations */}
        {travelInfo.destinations.length > 0 && (
          <div>
            <h4 className="text-sm font-medium text-gray-700 mb-2 flex items-center">
              <svg
                className="w-4 h-4 mr-2 text-primary"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"
                />
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"
                />
              </svg>
              Destinations
            </h4>
            <div className="flex flex-wrap gap-2">
              {travelInfo.destinations.map((dest, index) => (
                <span
                  key={index}
                  className="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full"
                >
                  {dest}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* Travelers */}
        {travelInfo.travelers && (
          <div>
            <h4 className="text-sm font-medium text-gray-700 mb-2 flex items-center">
              <svg
                className="w-4 h-4 mr-2 text-primary"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197m13.5-9a2.5 2.5 0 11-5 0 2.5 2.5 0 015 0z"
                />
              </svg>
              Travelers
            </h4>
            <p className="text-sm text-gray-600">{travelInfo.travelers}</p>
          </div>
        )}

        {/* Budget */}
        {travelInfo.budget && (
          <div>
            <h4 className="text-sm font-medium text-gray-700 mb-2 flex items-center">
              <svg
                className="w-4 h-4 mr-2 text-primary"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1"
                />
              </svg>
              Budget
            </h4>
            <p className="text-sm text-gray-600">{travelInfo.budget}</p>
          </div>
        )}

        {/* Travel Type */}
        {travelInfo.travelType.length > 0 && (
          <div>
            <h4 className="text-sm font-medium text-gray-700 mb-2 flex items-center">
              <svg
                className="w-4 h-4 mr-2 text-primary"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4"
                />
              </svg>
              Travel Type
            </h4>
            <div className="flex flex-wrap gap-2">
              {travelInfo.travelType.map((type, index) => (
                <span
                  key={index}
                  className="px-3 py-1 bg-primary/10 text-primary text-sm rounded-full"
                >
                  {type}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* Preferences */}
        {travelInfo.preferences.length > 0 && (
          <div>
            <h4 className="text-sm font-medium text-gray-700 mb-2 flex items-center">
              <svg
                className="w-4 h-4 mr-2 text-primary"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"
                />
              </svg>
              Preferences
            </h4>
            <div className="flex flex-wrap gap-2">
              {travelInfo.preferences.map((pref, index) => (
                <span
                  key={index}
                  className="px-3 py-1 bg-accent/10 text-accent text-sm rounded-full"
                >
                  {pref}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* Requirements */}
        {travelInfo.requirements && (
          <div>
            <h4 className="text-sm font-medium text-gray-700 mb-2 flex items-center">
              <svg
                className="w-4 h-4 mr-2 text-primary"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
                />
              </svg>
              Special Requirements
            </h4>
            <p className="text-sm text-gray-600">{travelInfo.requirements}</p>
          </div>
        )}

        {/* AI Analysis */}
        <div className="pt-4 border-t border-gray-200">
          <h4 className="text-sm font-medium text-gray-700 mb-2">
            AI Analysis
          </h4>
          <div className="bg-gray-50 rounded-lg p-3">
            <p className="text-sm text-gray-600 leading-relaxed">
              {travelData.analysis
                ? travelData.analysis.includes("```json")
                  ? "Structured travel data extracted and displayed above"
                  : travelData.analysis
                : "No detailed analysis available"}
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TravelCard;
