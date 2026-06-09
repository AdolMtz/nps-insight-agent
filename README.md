# NPS Insight Agent

> AI-powered agent that analyzes Net Promoter Score (NPS) and customer satisfaction data, providing actionable insights through natural language conversation.

Built for the **Microsoft Agents League Hackathon 2026** — Creative Apps track, powered by GitHub Copilot.

---

## What it does

NPS Insight Agent lets you ask questions about customer satisfaction data in plain language and get intelligent, data-driven answers instantly.

- **Conversational analysis** — Ask "Which membership type has the worst NPS?" and get a precise answer
- **Automatic KPI dashboard** — NPS Score, Promoters, Passives, Detractors, Satisfaction average
- **Segment breakdowns** — NPS by membership type, age group, gender, and preferred product
- **Actionable recommendations** — The agent identifies weak segments and suggests concrete actions
- **Multi-turn memory** — Maintains conversation context across multiple questions

---

## Architecture

```
User Question
      │
      ▼
Flask Web App (app.py)
      │
      ▼
NPS Agent (agent.py)
      │
      ├── Loads CSV data (pandas)
      ├── Computes KPIs (NPS, segments, averages)
      ├── Builds context prompt with data summary
      │
      ▼
GitHub Models API (GPT-4o-mini)
via azure.inference endpoint
      │
      ▼
Natural Language Response
      │
      ▼
Chat UI (templates/index.html)
```

**Microsoft IQ Integration:** GitHub Copilot was used throughout development for code generation, refactoring, and optimization — representing the Creative Apps challenge track.

---

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Python 3.14, Flask 3.1 |
| AI Model | GPT-4o-mini via GitHub Models |
| AI Assistant | GitHub Copilot (VS Code) |
| Data processing | pandas 3.0, numpy |
| Frontend | HTML5, CSS3, Vanilla JS |
| Dataset | Pulse Fitness Customer Satisfaction Survey (Kaggle) |

---

## Dataset

**Pulse Fitness Customer Satisfaction Survey**  
Source: [Kaggle — georgekassar/pulse-fitness-customer-satisfaction-survey](https://www.kaggle.com/datasets/georgekassar/pulse-fitness-customer-satisfaction-survey)

| Column | Description |
|---|---|
| Customer_ID | Unique identifier |
| Age_Group | 18-25, 26-35, 36-45, 46-55, 56+ |
| Gender | Male / Female |
| Income_Level | Low / Medium / High |
| Membership_Type | Monthly / Quarterly / Annual |
| Preferred_Product | Fitness product preference |
| Satisfaction_Rating | 1–5 scale |
| NPS_Score | 0–10 (Detractor ≤6, Passive 7-8, Promoter ≥9) |

---

## How to run locally

### Prerequisites
- Python 3.10+
- GitHub account (for Models API access)

### Setup

```bash
# Clone the repository
git clone https://github.com/AdolMtz/nps-insight-agent.git
cd nps-insight-agent

# Install dependencies
python -m pip install flask pandas openai python-dotenv

# Create environment file
echo "GITHUB_TOKEN=your_github_token_here" > .env

# Add the dataset
# Download from Kaggle and place as: data/survey.csv

# Run the agent
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

### Getting a GitHub Token
1. Go to GitHub → Settings → Developer settings → Personal access tokens
2. Generate a new classic token (no special scopes needed)
3. Add it to your `.env` file

---

## Sample questions you can ask

- *"What is the overall NPS score?"*
- *"Which membership type has the lowest satisfaction?"*
- *"What recommendations do you have to improve retention?"*
- *"How does NPS vary by age group?"*
- *"Who are our detractors and what segments do they belong to?"*
- *"¿Cuál es el NPS por tipo de membresía?"* (Spanish supported)

---

## Key insights from the data

- **NPS Score: 8.7** — Above industry average for fitness sector
- **Annual members** show the highest NPS (8.11) vs Monthly (7.2)
- **18-25 age group** has the lowest NPS (6.71) — highest priority segment
- **32 detractors** require immediate follow-up actions

---

## Project structure

```
nps-insight-agent/
├── app.py              # Flask application and routes
├── agent.py            # NPS analysis engine and AI integration
├── templates/
│   └── index.html      # Dashboard and chat UI
├── data/
│   └── survey.csv      # Customer satisfaction dataset
├── .env                # Environment variables (not committed)
├── .gitignore
└── README.md
```

---

## GitHub Copilot usage

This project was built with GitHub Copilot as a core development tool:

- **Code generation** — Agent logic, Flask routes, and data analysis functions
- **Refactoring** — Optimizing pandas operations and prompt engineering
- **Documentation** — Inline comments and README structure
- **Debugging** — Identifying edge cases in NPS calculation logic

---

## Author

**Sixto Adolfo Gorjón Martínez**  
Data Engineer | BI Developer  
📍 Ciudad de México, México  
GitHub: [@AdolMtz](https://github.com/AdolMtz)

---

*Microsoft Agents League Hackathon 2026 — Creative Apps Track*
