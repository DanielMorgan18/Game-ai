import os
import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import logging

from utils.recommender import Recommender
from utils.llm_parser import parse_with_llm, to_query_text

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ---- App & CORS ----
app = FastAPI(title="Game Recommender Chat API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # dev-friendly
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- Load data & model ----
try:
    DF = pd.read_csv(os.path.join(os.path.dirname(__file__), "games.csv"))
    RECO = Recommender(DF)
    logger.info(f"Loaded {len(DF)} games successfully")
except Exception as e:
    logger.error(f"Failed to load games data: {e}")
    raise

class ChatIn(BaseModel):
    message: str
    k: int = 6

@app.get("/")
async def root():
    return {"message": "Game Recommender API is running!", "games_count": len(DF)}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "games_loaded": len(DF)}

@app.post("/chat")
async def chat(inp: ChatIn):
    try:
        # Validate input
        if not inp.message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        if inp.k < 1 or inp.k > 20:
            raise HTTPException(status_code=400, detail="k must be between 1 and 20")
        
        # 1. Use LLM parser
        parsed = await parse_with_llm(inp.message)
        query_text = to_query_text(parsed)
        
        logger.info(f"Parsed message: {parsed}")
        logger.info(f"Query text: {query_text}")

        # 2. Local recommender results
        results = RECO.search(query_text, k=inp.k)
        
        if not results:
            return {
                "parsed": parsed,
                "reply": "I couldn't find any games matching your preferences. Try being more specific or check out some popular games!",
                "results": []
            }

        # 3. Enrich results with additional info
        enriched_results = []
        for r in results:
            # Add some computed fields
            r["score"] = r.get("relevance", 0.0)
            r["formatted_genre"] = r.get("genre", "").replace(";", ", ")
            r["formatted_platforms"] = r.get("platforms", "").replace(";", ", ")
            
            # Add popularity badge
            popularity = r.get("popularity", 0)
            if popularity >= 95:
                r["popularity_badge"] = "🔥 Very Popular"
            elif popularity >= 85:
                r["popularity_badge"] = "⭐ Popular"
            elif popularity >= 75:
                r["popularity_badge"] = "👍 Good"
            else:
                r["popularity_badge"] = "📊 Rated"
            
            enriched_results.append(r)

        # 4. Generate friendly reply
        if query_text.strip():
            reply = f"Based on your preferences ({query_text}), here are some great games for you:"
        else:
            reply = "Here are some popular games you might enjoy:"
        
        titles = [r["title"] for r in enriched_results]
        reply += " " + ", ".join(titles[:3]) + " and more!"

        return {
            "parsed": parsed,
            "reply": reply,
            "results": enriched_results
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/games")
async def get_games(limit: int = 10, offset: int = 0):
    """Get all games with pagination"""
    try:
        games = DF.iloc[offset:offset+limit].to_dict(orient="records")
        return {
            "games": games,
            "total": len(DF),
            "limit": limit,
            "offset": offset
        }
    except Exception as e:
        logger.error(f"Error getting games: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
