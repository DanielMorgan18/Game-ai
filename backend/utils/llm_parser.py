import re
from typing import Dict, List

def extract_keywords(text: str) -> List[str]:
    """Extract relevant keywords from user input"""
    # Common game-related keywords
    game_keywords = [
        # Genres
        'rpg', 'action', 'adventure', 'strategy', 'simulation', 'sports', 'racing', 'fps', 'tps',
        'platformer', 'puzzle', 'horror', 'indie', 'casual', 'arcade', 'fighting', 'shooter',
        'stealth', 'survival', 'sandbox', 'open-world', 'linear', 'story-driven', 'narrative',
        
        # Gameplay elements
        'multiplayer', 'single-player', 'co-op', 'competitive', 'cooperative', 'pvp', 'pve',
        'crafting', 'building', 'exploration', 'combat', 'stealth', 'puzzle-solving',
        'character-customization', 'progression', 'leveling', 'skill-trees',
        
        # Themes and settings
        'fantasy', 'sci-fi', 'medieval', 'modern', 'post-apocalyptic', 'cyberpunk', 'steampunk',
        'western', 'horror', 'comedy', 'drama', 'romance', 'mystery', 'thriller',
        
        # Platforms
        'pc', 'playstation', 'xbox', 'nintendo', 'switch', 'mobile', 'cross-platform',
        
        # Price and accessibility
        'free', 'paid', 'cheap', 'expensive', 'budget', 'premium',
        
        # Difficulty and pace
        'easy', 'hard', 'challenging', 'casual', 'relaxing', 'fast-paced', 'slow-paced',
        'stressful', 'calming', 'cozy', 'intense',
        
        # Visual style
        'pixel-art', '3d', '2d', 'realistic', 'cartoon', 'anime', 'stylized', 'minimalist',
        
        # Time commitment
        'short', 'long', 'endless', 'replayable', 'one-time', 'grindy'
    ]
    
    text_lower = text.lower()
    found_keywords = []
    
    for keyword in game_keywords:
        if keyword in text_lower:
            found_keywords.append(keyword)
    
    return found_keywords

async def parse_with_llm(message: str) -> Dict:
    """Parse user message to extract game preferences"""
    keywords = extract_keywords(message)
    
    # Extract genres mentioned
    genres = []
    genre_keywords = ['rpg', 'action', 'adventure', 'strategy', 'simulation', 'sports', 'racing', 
                     'fps', 'tps', 'platformer', 'puzzle', 'horror', 'indie', 'casual', 'arcade', 
                     'fighting', 'shooter', 'stealth', 'survival', 'sandbox', 'open-world']
    
    for keyword in keywords:
        if keyword in genre_keywords:
            genres.append(keyword)
    
    # Extract platforms mentioned
    platforms = []
    platform_keywords = ['pc', 'playstation', 'xbox', 'nintendo', 'switch', 'mobile']
    
    for keyword in keywords:
        if keyword in platform_keywords:
            platforms.append(keyword)
    
    # Extract tags/features
    tags = [kw for kw in keywords if kw not in genres and kw not in platforms]
    
    return {
        "raw": message,
        "keywords": keywords,
        "genres": genres,
        "platforms": platforms,
        "tags": tags
    }

def to_query_text(parsed: Dict) -> str:
    """Convert parsed data to search query text"""
    if not parsed:
        return ""
    
    # Combine all relevant information
    parts = []
    
    if parsed.get("genres"):
        parts.extend(parsed["genres"])
    
    if parsed.get("tags"):
        parts.extend(parsed["tags"])
    
    if parsed.get("platforms"):
        parts.extend(parsed["platforms"])
    
    # Add original message for context
    if parsed.get("raw"):
        parts.append(parsed["raw"])
    
    return " ".join(parts)
