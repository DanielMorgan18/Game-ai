import React, { useState, useRef, useEffect } from "react";
import GameCard from "./GameCard.jsx";

const API = "http://localhost:8000/chat";

export default function Chat() {
  const [messages, setMessages] = useState([
    { role: "ai", text: "Hi! Tell me what kind of game you're in the mood for." }
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const listRef = useRef(null);

  useEffect(() => {
    listRef.current?.scrollTo({ top: listRef.current.scrollHeight, behavior: "smooth" });
  }, [messages, loading]);

  const send = async () => {
    const text = input.trim();
    if (!text) return;
    
    setMessages((m) => [...m, { role: "user", text }]);
    setInput("");
    setLoading(true);
    
    try {
      const res = await fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text, k: 6 })
      });
      
      if (!res.ok) {
        throw new Error(`HTTP error! status: ${res.status}`);
      }
      
      const data = await res.json();
      const recs = data.results || [];
      
      setMessages((m) => [...m, { role: "ai", text: data.reply, recs }]);
    } catch (e) {
      console.error("Error:", e);
      setMessages((m) => [...m, { 
        role: "ai", 
        text: "⚠️ Could not reach the server. Please make sure the backend is running on http://localhost:8000" 
      }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full p-4">
      <div 
        ref={listRef} 
        className="flex-1 overflow-y-auto space-y-4 mb-4"
      >
        {messages.map((m, idx) => (
          <div key={idx} className={`flex ${m.role === "user" ? "justify-end" : "justify-start"}`}>
            <div className={`max-w-[70%] rounded-2xl px-4 py-3 ${
              m.role === "user" 
                ? "bg-blue-600 text-white rounded-br-md" 
                : "bg-gray-800 border border-gray-700 rounded-bl-md"
            }`}>
              <div className="whitespace-pre-wrap">{m.text}</div>
              {m.recs && m.recs.length > 0 && (
                <div className="flex flex-wrap gap-3 mt-3">
                  {m.recs.map((r) => (
                    <GameCard key={r.title} game={r} />
                  ))}
                </div>
              )}
            </div>
          </div>
        ))}
        {loading && (
          <div className="flex justify-start">
            <div className="bg-gray-800 border border-gray-700 rounded-2xl rounded-bl-md px-4 py-3">
              <div className="flex items-center space-x-2">
                <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                <span>AI is thinking...</span>
              </div>
            </div>
          </div>
        )}
      </div>

      <div className="flex gap-3">
        <input
          type="text"
          placeholder="e.g. cozy open-world with crafting on Switch, not too hard"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && send()}
          className="flex-1 bg-gray-800 border border-gray-700 rounded-xl px-4 py-3 text-white placeholder-gray-400 focus:outline-none focus:border-blue-500"
          disabled={loading}
        />
        <button 
          onClick={send} 
          disabled={loading || !input.trim()}
          className="bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 disabled:cursor-not-allowed text-white px-6 py-3 rounded-xl font-medium transition-colors"
        >
          Send
        </button>
      </div>
    </div>
  );
}


