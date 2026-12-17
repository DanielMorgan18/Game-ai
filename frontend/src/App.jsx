import React from "react";
import Chat from "../components/Chat.jsx";

export default function App() {
  return (
    <div className="flex flex-col h-screen bg-gray-100 dark:bg-gray-900 text-gray-900 dark:text-white">
      {/* Header */}
      <header className="p-4 flex justify-between items-end border-b border-gray-300 dark:border-gray-700">
        <div>
          <h1 className="text-2xl font-bold">🎮 Game Recommender (Chat)</h1>
          <p className="opacity-80 text-sm mt-1">
            Describe your mood or the kind of game you want. I'll suggest titles instantly.
          </p>
        </div>
        <a
          href="https://rawg.io"
          target="_blank"
          rel="noopener noreferrer"
          className="opacity-60 text-xs hover:underline"
        >
          Data: sample CSV (extend as you like)
        </a>
      </header>

      {/* Chat */}
      <main className="flex-1 overflow-hidden">
        <Chat />
      </main>

      {/* Footer */}
      <footer className="p-3 text-xs text-center opacity-70 border-t border-gray-300 dark:border-gray-700">
        💡 Tip: try <span className="italic">"cozy farming game like Stardew but more exploration on Switch"</span>.
      </footer>
    </div>
  );
}
