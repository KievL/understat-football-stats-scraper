# 🎯 Statistics Analysis - Understat

Web application for analyzing player and team statistics from Understat, extracting shot, goal, and xG data.

## 🚀 Features

### 👤 Player Analysis
- Extracts data from the last N matches of any player
- Shows shots, goals, and xG per match
- Calculates averages and general statistics
- **NEW**: Displays player name automatically extracted from the page
- **NEW**: Calculates and shows standard deviation of shots
- **NEW**: Interactive visual charts with shot patterns and goals vs xG comparison

### 🏟️ Team Analysis
- Lists all team players ordered by shots per game average
- Shows individual statistics for each player
- Calculates team totals and averages
- **NEW**: Improved sorting by shots per game (highest to lowest)

## 🐳 Running with Docker

### Docker Compose (Recommended)

```bash
# Build and run
docker-compose up --build

# Run in background
docker-compose up -d --build

# Stop containers
docker-compose down
```

### Docker only

```bash
# Build image
docker build -t understat-analyzer .

# Run container
docker run -p 7860:7860 understat-analyzer
```

## 🌐 Access

- **Application:** http://localhost:7860

## 📋 Example URLs

### Players
- **Raphinha:** https://understat.com/player/8026
- **Vini Jr:** https://understat.com/player/12294
- **Haaland:** https://understat.com/player/4180
- **Mbappé:** https://understat.com/player/3187

### Teams
- **Real Madrid:** https://understat.com/team/Real_Madrid/2023
- **Barcelona:** https://understat.com/team/Barcelona/2023
- **Man City:** https://understat.com/team/Manchester_City/2023
- **PSG:** https://understat.com/team/Paris_Saint_Germain/2023

## 💻 Local Execution (Without Docker)

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

## 📁 Project Structure

```
├── app.py                 # Main Gradio interface with visualizations
├── requirements.txt       # Python dependencies (including matplotlib)
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker orchestration
├── .dockerignore        # Files ignored by Docker
└── README.md            # Documentation
```

## 🔧 Technologies

- **Python 3.10**
- **Gradio** - Web interface
- **Requests** - HTTP requests
- **BeautifulSoup** - HTML parsing
- **Matplotlib** - Data visualization and charts
- **Statistics** - Statistical calculations (standard deviation)
- **Docker** - Containerization

## 📊 Extracted Data

### For Players
- Shots per match
- Goals scored
- Expected Goals (xG)
- Averages per match
- **Standard deviation of shots** - Shows consistency in shooting patterns
- **Player name** - Automatically extracted and displayed
- **Visual charts** - Interactive graphs showing shot patterns and goals vs xG

### For Teams
- Player ranking by shots per game average
- Individual statistics
- Team totals
- Averages per player
- **Improved sorting** - Players ordered by shots per game (most active first)

## 🛠️ Development

```bash
# Clone repository
git clone <repository-url>
cd bet-agent

# Run with Docker
docker-compose up --build

# Or run locally
pip install -r requirements.txt
python app.py
```

## 🆕 Latest Updates

### Version 2.0 Features
- **Player Name Display**: Automatically extracts and shows player names
- **Statistical Analysis**: Added standard deviation calculation for shot consistency
- **Visual Charts**: Interactive matplotlib graphs showing:
  - Shot patterns with mean and standard deviation bands
  - Goals vs Expected Goals (xG) comparison
- **Improved Team Analysis**: Better sorting by shots per game average
- **Enhanced UI**: Side-by-side layout with text analysis and visual charts

## 📝 License

This project is for educational and sports data analysis purposes.
