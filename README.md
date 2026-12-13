
# 🌦️ Atmos AI — Intelligent Weather Assistant

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Google ADK](https://img.shields.io/badge/Google_ADK-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_AI-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

> Know your sky. Plan smarter. Experience weather intelligence.

Atmos AI is a full-stack, AI-powered weather intelligence application that combines real-time meteorological data, agentic AI, and an immersive weather dashboard to deliver an intuitive and informative forecasting experience.

Built using Google Agent Development Kit (ADK), Gemini, FastAPI, and Open-Meteo, Atmos AI enables users to explore global weather conditions, visualize forecasts, and ask natural-language questions about the weather.

---

## 🌐 Live Demo

Deployment in progress.

- Frontend: Vercel (planned)
- Backend: Render (planned)

---

## ✨ Key Features

### 🌍 Real-Time Weather Intelligence

- Worldwide city-based weather search
- Real-time temperature and weather conditions
- Seven-day weather forecasts
- 24-hour temperature visualization
- Daily precipitation probability
- Humidity and apparent temperature
- Wind speed and direction
- Location-specific sunrise and sunset timings
- Local time and timezone information
- Celsius and Fahrenheit temperature conversion

### 🤖 AI-Powered Weather Assistant

- Natural-language weather queries
- Google ADK-based agent orchestration
- Gemini-powered reasoning
- Dynamic weather and local-time tool execution
- Location-aware weather assistance
- Weather-based activity recommendations
- Outdoor planning assistance
- Contextual interpretation of forecasts

The AI agent is instructed to retrieve weather information through external tools instead of inventing weather readings.

### 🎨 Premium User Experience

- Cinematic weather dashboard
- Glassmorphism-inspired interface
- CSS-based 3D-style weather elements
- Animated sun, moon, clouds, and rainfall
- Weather-responsive backgrounds
- Automatic day and night visual themes
- Hourly temperature charts
- Wind direction visualization
- Responsive desktop and mobile layouts
- Loading states and error feedback

### 🔐 Backend and Security

- RESTful API architecture
- Server-side Gemini API key management
- Configurable CORS policy
- Basic IP-based rate limiting
- Request validation
- External API error handling
- AI request timeout management
- Docker-based deployment configuration

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, FastAPI |
| AI Framework | Google Agent Development Kit |
| Large Language Model | Google Gemini |
| Weather Data | Open-Meteo Forecast API |
| Geocoding | Open-Meteo Geocoding API |
| Data Visualization | SVG, CSS, JavaScript |
| Session Management | ADK InMemorySessionService |
| Containerization | Docker |
| Frontend Hosting | Vercel (planned) |
| Backend Hosting | Render (planned) |
| Version Control | Git and GitHub |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User] --> F[Atmos AI Frontend]
    F --> B[FastAPI Backend]

    B --> W[Weather Service]
    B --> A[Google ADK Agent]

    A <--> G[Gemini LLM]
    A --> T[Weather and Local Time Tools]

    T --> W
    W --> O[Open-Meteo Forecast API]
    W --> C[Open-Meteo Geocoding API]

    B --> F
```

The frontend communicates with the FastAPI backend through REST endpoints. The backend retrieves meteorological data from Open-Meteo and orchestrates the Google ADK agent for natural-language weather queries.

Gemini credentials remain exclusively on the backend.

---

## 🧠 AI Agent Workflow

```mermaid
flowchart TD
    A[User Weather Query] --> B[FastAPI Endpoint]
    B --> C[Google ADK Runner]
    C --> D[Gemini Reasoning]
    D --> E{Weather or Time Data Required?}

    E -->|Yes| F[Execute Agent Tool]
    F --> G[Retrieve External Data]
    G --> D

    E -->|No| H[Generate Response]
    H --> I[Return Response to Frontend]
```

### Available Agent Tools

| Tool | Description |
|---|---|
| get_weather | Retrieves current weather and seven-day forecasts |
| get_current_time | Retrieves location-specific local time |

---

## 📂 Project Structure

```text
weather-assistant-adk/
│
├── app/
│   ├── __init__.py
│   ├── agent.py
│   ├── fast_api_app.py
│   ├── weather.py
│   └── app_utils/
│       ├── telemetry.py
│       └── typing.py
│
├── frontend/
│   ├── index.html
│   ├── app.js
│   └── config.js
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── eval/
│
├── .gitignore
├── agents-cli-manifest.yaml
├── DEPLOYMENT.md
├── Dockerfile
├── GEMINI.md
├── pyproject.toml
├── render.yaml
├── requirements.txt
├── uv.lock
└── README.md
```

---

## ⚙️ Local Installation

### Prerequisites

- Python 3.11 or newer
- Git
- Gemini API key
- Internet connection

### 1. Clone the repository

```bash
git clone https://github.com/ayushk2263-lang/weather-assistant-adk.git
cd weather-assistant-adk
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Obtain a Gemini API key from:

https://aistudio.google.com/apikey

Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="your_api_key"
$env:ALLOW_ORIGINS="http://localhost:5500"
```

Linux or macOS:

```bash
export GEMINI_API_KEY="your_api_key"
export ALLOW_ORIGINS="http://localhost:5500"
```

### 5. Start the backend

```bash
python -m uvicorn app.fast_api_app:app --port 8000
```

Backend:

http://localhost:8000

Interactive API documentation:

http://localhost:8000/docs

### 6. Configure the frontend

Update `frontend/config.js`:

```javascript
window.API_BASE = "http://localhost:8000";
```

### 7. Start the frontend

Open another terminal:

```bash
python -m http.server 5500 --directory frontend
```

Visit:

http://localhost:5500

---

## 🔑 Environment Variables

| Variable | Description | Required |
|---|---|---|
| GEMINI_API_KEY | Gemini authentication key | For AI features |
| GEMINI_MODEL | Gemini model identifier | No |
| ALLOW_ORIGINS | Allowed frontend origins | For production configuration |

The default model is `gemini-2.5-flash`, subject to API availability.

Never expose API keys in frontend JavaScript or commit credentials to GitHub.

---

## 📡 API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Backend health and AI configuration status |
| GET | /api/weather?city=Patna | Current weather and forecast |
| POST | /api/chat | AI-powered weather assistance |
| GET | /docs | Interactive API documentation |

### Weather Request

```bash
curl "http://localhost:8000/api/weather?city=Patna"
```

### AI Chat Request

```json
{
  "message": "Will I need an umbrella tomorrow?",
  "city": "Patna"
}
```

Send the JSON payload to `POST /api/chat`.

---

## 💬 Example AI Queries

- What is the current weather in London?
- Will it rain tomorrow in Patna?
- What is the best time for an outdoor activity?
- Should I carry an umbrella today?
- What is the local time in Tokyo?
- What will the weather be like over the next seven days?
- Is tomorrow suitable for travelling?

---

## 🚀 Deployment

### Backend — Render

1. Connect the GitHub repository to Render.
2. Create a new Web Service.
3. Select the Docker runtime.
4. Configure the required environment variables.
5. Set the health check endpoint to `/health`.
6. Deploy and verify the API endpoints.

### Frontend — Vercel

1. Import the GitHub repository into Vercel.
2. Set the root directory to `frontend`.
3. Select the Other framework preset.
4. Set the output directory to `.`.
5. Update `frontend/config.js` with the deployed backend URL.
6. Deploy the frontend.
7. Configure the Vercel origin in the backend CORS settings.

Refer to [DEPLOYMENT.md](DEPLOYMENT.md) for additional details.

---

## 📋 Current Limitations

- AI conversations are currently stateless.
- City searches select the first matching geocoding result.
- Rate limiting is process-local and IP-based.
- Free-tier hosting may introduce cold-start delays.
- AI functionality depends on Gemini API availability and quotas.
- Legacy cloud-specific tests require adaptation.
- Production deployment and end-to-end validation are pending.

Weather forecasts are estimates and should not replace official severe-weather warnings.

---

## 🔮 Future Enhancements

- Interactive weather radar and maps
- Air Quality Index monitoring
- Severe-weather notifications
- Browser-based location detection
- City search autocomplete
- Persistent AI conversation history
- Saved favourite locations
- Multi-city weather comparison
- Progressive Web App support
- Advanced 3D weather visualization
- Expanded automated testing and CI/CD

---

## 🎯 Project Objectives

Atmos AI demonstrates practical implementation of:

- Full-stack application development
- Agentic AI and tool orchestration
- Large language model integration
- REST API development
- Third-party API integration
- Real-time data visualization
- Responsive frontend engineering
- Secure credential management
- Containerized cloud deployment

---

## 🙏 Acknowledgements

- Google Agent Development Kit
- Google Gemini
- Open-Meteo
- FastAPI
- The original Google ADK project template and contributors

Weather data is provided by [Open-Meteo](https://open-meteo.com/).

---

## 👨‍💻 Developer

**Ayush Kumar**

B.Tech — Information Technology  
SASTRA Deemed University

Interested in Software Engineering, Full-Stack Development, Backend Systems, and Agentic AI.

[![GitHub](https://img.shields.io/badge/GitHub-ayushk2263--lang-181717?style=for-the-badge&logo=github)](https://github.com/ayushk2263-lang)

---

<p align="center">
  <b>Atmos AI — Where Weather Meets Intelligence.</b>
</p>

<p align="center">
  If you find this project interesting, consider giving it a ⭐.
</p>
