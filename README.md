# FIFA ScoutGPT ⚽🤖

## AI-Powered Football Data Assistant

FIFA ScoutGPT is an AI-powered football scouting and analytics platform developed as part of a prototype assignment focused on data analysis, filtering logic, AI integration, and rapid application development.

The application combines structured FIFA player data with Machine Learning and Google Gemini AI to help users explore football datasets, compare players, identify young talents, discover transfer targets, generate scouting reports, and obtain AI-powered football insights.

---

## Assignment Objective

Build a football data assistant capable of answering questions such as:

* Show me the top 10 players by overall rating
* Find the best young players under age 23
* Compare Messi and Ronaldo
* Show the best strikers with pace above 85
* Identify teams with the highest average player ratings
* Provide analysis of the best value players

---

## Solution Delivered

The final application exceeds the assignment requirements by providing:

✅ AI-powered football assistant

✅ Player comparison engine with radar visualizations

✅ Machine Learning-based similarity recommendations

✅ Transfer replacement finder

✅ AI scouting report generator with PDF export

✅ Analytics dashboard and club rankings

✅ CSV upload support for custom FIFA datasets

✅ Interactive player profile explorer

✅ Structured outputs including tables, rankings, charts, and AI-generated summaries

---

## Assignment Requirements Coverage

| Requirement                         | Status                  |
| ----------------------------------- | ----------------------- |
| CSV / Structured Dataset            | ✅ Implemented           |
| User Query Interface                | ✅ Streamlit Application |
| Top N Rankings                      | ✅ Implemented           |
| Player Comparison                   | ✅ Implemented           |
| Filtering by Age / Position / Value | ✅ Implemented           |
| Team-Level Aggregation              | ✅ Implemented           |
| Best Value Player Analysis          | ✅ Implemented           |
| AI-Powered Insights                 | ✅ Implemented           |
| Error Handling                      | ✅ Implemented           |
| CSV Upload Support                  | ✅ Implemented           |

The project not only satisfies the requested prototype requirements but also extends them with Machine Learning-driven player recommendations, AI-generated scouting reports, transfer replacement analysis, and interactive football analytics dashboards.

---

## Key Features

### 🏆 Top Players Analysis

* View top players based on overall rating
* Ranking and sorting functionality
* Structured tabular output

### ⭐ Young Talent Discovery

* Find the best young players under a specific age
* Analyze future potential ratings

### 💎 Hidden Gems Detection

* Identify undervalued players with strong potential

### ⚔️ Player Comparison

* Compare two players side-by-side
* Radar chart visualization
* Attribute comparison

### 🔍 Similar Player Recommendation Engine

* Machine Learning-based player similarity system
* Uses StandardScaler and Cosine Similarity

### 👤 Player Profile Explorer

* Detailed player information
* Club, nationality, age, value and attributes
* Radar chart visualization
* AI-generated scouting summary

### 🔄 Transfer Replacement Finder

* Find alternative players with similar characteristics
* Useful for scouting and recruitment analysis

### 🤖 AI Scout Report Generator

* Generates automated scouting reports
* Includes strengths, weaknesses, development outlook and similar players
* PDF export support

### 📊 Analytics Dashboard

* Interactive football analytics visualizations
* Club analysis
* Position distribution
* Rating insights
* Market value insights

### 🌍 Club Rankings

* Rank clubs based on average player ratings

### 💬 ScoutGPT Assistant

* AI-powered football assistant
* Answers football-related questions
* Provides dataset-driven insights and analysis

### 📂 CSV Dataset Upload

* Upload custom FIFA datasets
* Dynamic analysis of uploaded data

---

## 📸 Application Screenshots

### 🏠 Home

![Home](screenshots/home.png)

![Home Dashboard](screenshots/home1.png)

---

### 🏆 Top Players

![Top Players](screenshots/top_players.png)

---

### ⭐ Young Talents

![Young Talents](screenshots/young_talents.png)

---

### ⚔️ Compare Players

![Compare Players](screenshots/compare_players.png)

![Radar Comparison](screenshots/compare_players1.png)

![Statistics Comparison](screenshots/compare_players2.png)

---

### 📊 Analytics Dashboard

![Analytics Dashboard](screenshots/Analytics%20Dashboard.png)

![Analytics Dashboard 2](screenshots/Analytics%20Dashboard1.png)

---

### 👤 Player Profile

![Player Profile](screenshots/Player%20Profile.png)

---

### 🤖 AI Scout

![AI Scout](screenshots/AI%20Scout.png)


---

### 💬 Chat Assistant

![Chat Assistant](screenshots/chat_assistant.png)











## Dataset Used

### FIFA Player Dataset (CSV)

The dataset contains football player information including:

* Player Name
* Age
* Nationality
* Club
* Position
* Overall Rating
* Potential
* Market Value
* Wage
* Pace
* Shooting
* Passing
* Dribbling
* Defending
* Physical Attributes

---

## Technologies Used

### Frontend

* Streamlit

### Data Processing

* Pandas
* NumPy

### Machine Learning

* Scikit-learn

### Visualization

* Plotly
* Matplotlib

### AI Integration

* Google Gemini AI

### Reporting

* ReportLab

---

## Where AI / LLMs Were Used

Google Gemini AI was integrated for:

* Player scouting summaries
* AI-generated player analysis
* Football insights
* Chat Assistant responses
* AI Scout Report generation
* Football recommendations

The LLM enhances structured football data with natural language explanations and scouting intelligence.

---

## Machine Learning Components

### Similar Player Recommendation System

The project uses:

* StandardScaler
* Cosine Similarity

to identify statistically similar players based on:

* Overall Rating
* Potential
* Pace
* Shooting
* Passing
* Dribbling
* Defending
* Physical Attributes

---

## How To Run

### 1. Clone Repository

```bash
git clone <repository-url>
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### 4. Run Application

```bash
streamlit run app.py
```

---

## Features Demonstrated

The application supports:

* Top N Ranking
* Player Comparison
* Position Filtering
* Age Filtering
* Team Aggregation
* Similarity Search
* Value Analysis
* AI-Powered Insights
* CSV Upload Handling

---

## Error Handling

The application handles:

* Missing datasets
* Invalid queries
* Missing player information
* Empty search results
* Missing attribute values
* Unsupported user inputs

---

## Known Limitations

* Uses a static FIFA dataset
* No live football data integration
* AI responses depend on Gemini API availability
* Similarity recommendations depend on dataset quality
* Transfer analysis is based on available player attributes

---

## Future Improvements

* Live football statistics integration
* Advanced player recommendation engine
* Tactical analysis module
* Transfer prediction system
* Team performance forecasting
* Multi-season comparison support

---

## Author

**Adnan Kamal**

B.Tech – Artificial Intelligence & Data Science

Dr. Akhilesh Das Gupta Institute of Professional Studies

Delhi, India

---

## Project Status

✅ Functional Prototype Completed

✅ Assignment Requirements Covered

✅ AI Integration Completed

✅ Machine Learning Features Implemented

✅ Interactive Analytics Dashboard Developed

✅ Streamlit Application Ready

✅ Deployment Ready
