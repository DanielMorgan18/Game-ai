import React from "react";

export default function GameCard({ game }) {
  const { 
    title, 
    description, 
    genre, 
    tags, 
    platforms, 
    price, 
    popularity, 
    relevance,
    formatted_genre,
    formatted_platforms,
    popularity_badge,
    score
  } = game;
  
  return (
    <div className="w-64 bg-gray-800 border border-gray-700 rounded-xl p-4 hover:border-gray-600 transition-colors">
      <div className="flex justify-between items-start mb-2">
        <h3 className="font-bold text-white text-sm leading-tight">{title}</h3>
        {popularity_badge && (
          <span className="text-xs bg-yellow-600 text-white px-2 py-1 rounded-full">
            {popularity_badge}
          </span>
        )}
      </div>
      
      <div className="text-gray-400 text-xs mb-3">
        {formatted_genre || genre}
      </div>
      
      <div className="text-gray-300 text-xs leading-relaxed mb-3 line-clamp-3">
        {description?.slice(0, 120) || ""}
        {(description?.length || 0) > 120 ? "..." : ""}
      </div>
      
      <div className="space-y-2 text-xs">
        <div className="flex justify-between text-gray-400">
          <span>Platforms:</span>
          <span className="text-gray-300">{formatted_platforms || platforms}</span>
        </div>
        
        <div className="flex justify-between text-gray-400">
          <span>Price:</span>
          <span className={`font-medium ${price === 'Free' ? 'text-green-400' : 'text-blue-400'}`}>
            {price}
          </span>
        </div>
        
        <div className="flex justify-between text-gray-400">
          <span>Popularity:</span>
          <span className="text-gray-300">{popularity}/100</span>
        </div>
        
        {typeof score === "number" && score > 0 && (
          <div className="flex justify-between text-gray-400">
            <span>Relevance:</span>
            <span className="text-gray-300">{score.toFixed(2)}</span>
          </div>
        )}
      </div>
    </div>
  );
}
