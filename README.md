# Game Recommender Chat System

A modern game recommendation system with a chat interface that helps users discover games based on their preferences.

## Features

- 🎮 **Smart Game Recommendations**: Uses TF-IDF vectorization and cosine similarity for intelligent game matching
- 💬 **Natural Language Chat**: Understands user preferences through keyword extraction
- 🎨 **Modern UI**: Beautiful, responsive interface built with React and Tailwind CSS
- 📊 **Rich Game Data**: Includes genres, platforms, popularity scores, and detailed descriptions
- ⚡ **Fast API**: Built with FastAPI for quick responses

## Project Structure

```
game ai/
├── backend/
│   ├── main.py              # FastAPI server
│   ├── games.csv            # Game database
│   ├── requirements.txt     # Python dependencies
│   └── utils/
│       ├── recommender.py   # Recommendation engine
│       └── llm_parser.py    # Natural language processing
└── frontend/
    ├── src/
    │   ├── App.jsx          # Main app component
    │   ├── main.jsx         # App entry point
    │   └── index.css        # Tailwind CSS
    ├── components/
    │   ├── Chat.jsx         # Chat interface
    │   └── GameCard.jsx     # Game display cards
    ├── package.json         # Node.js dependencies
    └── tailwind.config.js   # Tailwind configuration
```

## Setup Instructions

### Backend Setup

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the backend server:**
   ```bash
   python main.py
   ```
   
   The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm run dev
   ```
   
   The frontend will be available at `http://localhost:5173`

## Usage

1. Open your browser and go to `http://localhost:5173`
2. Type your game preferences in natural language, for example:
   - "I want a cozy farming game like Stardew Valley"
   - "Show me fast-paced action games on PC"
   - "I'm looking for free multiplayer games on Switch"
   - "Give me challenging RPGs with good stories"
3. The system will analyze your request and recommend relevant games

## API Endpoints

- `GET /` - API status and game count
- `GET /health` - Health check
- `POST /chat` - Main chat endpoint for game recommendations
- `GET /games` - Get all games with pagination

## How It Works

1. **Natural Language Processing**: The system extracts keywords from user input to understand preferences
2. **Feature Vectorization**: Game data is converted to TF-IDF vectors for similarity matching
3. **Recommendation Engine**: Uses cosine similarity to find the most relevant games
4. **Response Generation**: Formats results with popularity badges and formatted information

## Game Database

The system includes a curated database of 24 popular games with detailed information:
- Game titles and descriptions
- Genres and tags
- Platform availability
- Price information (Free/Paid)
- Popularity scores
- Multiplayer support

## Customization

### Adding More Games

Edit `backend/games.csv` to add more games. The CSV should have these columns:
- `title`: Game name
- `genre`: Semicolon-separated genres
- `tags`: Semicolon-separated tags
- `description`: Game description
- `platforms`: Semicolon-separated platforms
- `multiplayer`: Boolean (True/False)
- `price`: "Free" or "Paid"
- `popularity`: Score from 0-100

### Modifying the Recommendation Algorithm

Edit `backend/utils/recommender.py` to adjust the recommendation logic:
- Change feature weights
- Modify similarity calculations
- Add new filtering options

## Troubleshooting

### Backend Issues
- Make sure Python 3.8+ is installed
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Verify the games.csv file exists and is readable

### Frontend Issues
- Ensure Node.js 16+ is installed
- Run `npm install` to install dependencies
- Check that the backend is running on port 8000

### Common Errors
- **"Could not reach the server"**: Make sure the backend is running on `http://localhost:8000`
- **Import errors**: Verify all dependencies are installed
- **CORS errors**: The backend is configured to allow all origins for development

## Technologies Used

- **Backend**: FastAPI, pandas, scikit-learn, numpy
- **Frontend**: React, Tailwind CSS, Vite
- **ML**: TF-IDF vectorization, cosine similarity
- **Data**: CSV-based game database

## License

This project is open source and available under the MIT License.
