
# 🌦️ Atmos AI — Premium Edition

### Intelligent Weather Forecasting & AI-Powered Weather Assistant

Atmos AI is a full-stack weather intelligence application that combines real-time weather data, interactive visualizations, and a conversational AI assistant powered by Google Gemini and Google Agent Development Kit (ADK).

Built with a modern, responsive interface and a cloud-deployed Python backend, Atmos AI transforms conventional weather forecasting into an interactive and intelligent experience.

[![Live Demo](https://img.shields.io/badge/Live_Demo-Atmos_AI-06B6D4?style=for-the-badge&logo=vercel)](https://atmos-ai-iota.vercel.app/)
[![Backend](https://img.shields.io/badge/Backend-Render-46E3B7?style=for-the-badge&logo=render)](https://atmos-ai-backend.onrender.com/docs)
[![GitHub](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/ayushk2263-lang/weather-assistant-adk)

---

## 🚀 Live Deployment

| Resource | URL |
|----------|-----|
| Live Application | [Launch Atmos AI](https://atmos-ai-iota.vercel.app/) |
| Backend API | [Render Backend](https://atmos-ai-backend.onrender.com) |
| API Documentation | [Swagger UI](https://atmos-ai-backend.onrender.com/docs) |
| Health Check | [Backend Health](https://atmos-ai-backend.onrender.com/health) |

> The backend is hosted on Render's free tier. Initial requests may experience a cold-start delay.

---

## ✨ Key Features

### 🌍 Real-Time Weather Intelligence

- Worldwide city-based weather search
- Automatic geographical coordinate resolution
- Real-time temperature and apparent temperature
- Relative humidity monitoring
- Wind speed and direction
- Precipitation information
- Day and night detection
- Location-specific timezone and local time
- Sunrise and sunset information

### 📊 Advanced Weather Forecasting

- Seven-day weather forecasts
- Interactive 24-hour temperature visualization
- Hourly precipitation probability
- Daily minimum and maximum temperatures
- Weather condition indicators
- Celsius and Fahrenheit conversion

### 🤖 AI-Powered Weather Assistant

- Conversational assistant powered by Google Gemini
- Google Agent Development Kit (ADK) integration
- Natural-language weather queries
- Location-aware conversations
- Weather-related recommendations and insights
- Agent-based tool integration
- Server-side AI processing

### 🎨 Premium User Experience

- Modern glassmorphism-inspired interface
- Dynamic weather animations
- Responsive desktop and mobile layout
- Interactive weather dashboard
- 3D-inspired visual elements
- Integrated conversational interface
- Dynamic weather condition indicators

### 🔐 Backend Security & Reliability

- Server-side API key management
- Environment-based configuration
- Cross-Origin Resource Sharing (CORS)
- Request rate limiting
- Input validation using Pydantic
- Weather provider timeout handling
- Structured API error responses
- Exception logging
- Docker-based deployment
- Backend health monitoring

---

## 🛠️ Technology Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)

| Layer | Technology |
|-------|------------|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python 3.12, FastAPI |
| AI Framework | Google Agent Development Kit (ADK) |
| Large Language Model | Google Gemini |
| Weather Provider | Open-Meteo Forecast API |
| Geocoding | Open-Meteo Geocoding API |
| Data Validation | Pydantic |
| ASGI Server | Uvicorn |
| Timezone Management | Python ZoneInfo, tzdata |
| Containerization | Docker |
| Frontend Hosting | Vercel |
| Backend Hosting | Render |
| Version Control | Git & GitHub |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User] --> F[Atmos AI Frontend]
    F -->|HTTPS REST API| B[FastAPI Backend]

    B --> V[Input Validation]
    V --> R[Rate Limiting and Request Handling]

    R --> W[Weather Integration]
    R --> A[Google ADK Agent]

    W --> G[Open-Meteo Geocoding API]
    W --> O[Open-Meteo Forecast API]

    A --> L[Google Gemini]
    A --> T[Agent Tools]

    G --> W
    O --> W

    W --> B
    L --> A
    A --> B

    B -->|JSON Response| F
    F --> D[Interactive Weather Dashboard]
    F --> C[Conversational AI Interface]
```

### Architecture Overview

Atmos AI follows a decoupled client-server architecture:

- The frontend manages user interaction, visualization and presentation.
- FastAPI handles API requests, validation, rate limiting and orchestration.
- Open-Meteo provides geographical and meteorological information.
- Google ADK manages the conversational agent workflow.
- Google Gemini generates natural-language responses.
- Docker provides a consistent backend runtime environment.
- Vercel and Render independently host the frontend and backend.

This separation enables independent deployment and maintenance of application components.

---

## 📂 Core Project Structure

```text
weather-assistant-adk/
│
├── app/
│   ├── agent.py
│   ├── fast_api_app.py
│   ├── weather.py
│   └── app_utils/
│
├── frontend/
│   ├── index.html
│   ├── app.js
│   └── config.js
│
├── tests/
├── Dockerfile
├── requirements.txt
├── pyproject.toml
├── uv.lock
├── render.yaml
├── DEPLOYMENT.md
├── GEMINI.md
├── agents-cli-manifest.yaml
├── .gitignore
└── README.md
```

### Core Modules

| Module | Responsibility |
|--------|----------------|
| `app/agent.py` | Google ADK agent configuration |
| `app/fast_api_app.py` | REST API endpoints and middleware |
| `app/weather.py` | Geocoding, weather retrieval and timezone processing |
| `app/app_utils/` | Supporting application utilities |
| `frontend/index.html` | User interface |
| `frontend/app.js` | Frontend logic and API communication |
| `frontend/config.js` | Backend URL configuration |
| `Dockerfile` | Containerized backend environment |
| `requirements.txt` | Python dependencies |

---

## ⚙️ How It Works

### Weather Forecasting Workflow

1. The user searches for a city.
2. The frontend sends a request to the FastAPI backend.
3. The geocoding service resolves the city into geographical coordinates.
4. The forecast service retrieves current, hourly and daily weather data.
5. The backend processes the weather response and local timezone.
6. Structured JSON data is returned to the frontend.
7. The dashboard displays weather information and interactive forecasts.

### AI Assistant Workflow

1. The user submits a natural-language question.
2. The frontend sends the question and selected city to the backend.
3. Google ADK initializes an agent session.
4. The agent processes the request using Gemini and its configured tools.
5. The generated response is returned through the REST API.
6. The frontend displays the answer in the conversational interface.

---

## 📡 REST API Reference

### Base URL

```text
https://atmos-ai-backend.onrender.com
```

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Backend health and AI configuration status |
| GET | `/api/weather` | Retrieve weather data for a city |
| POST | `/api/chat` | Interact with the AI assistant |
| GET | `/docs` | Interactive Swagger documentation |
| GET | `/openapi.json` | OpenAPI specification |

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "ok",
  "ai_configured": true
}
```

### Weather Forecast

```http
GET /api/weather?city=Patna
```

Example response structure:

```json
{
  "location": "Patna, India",
  "timezone": "Asia/Kolkata",
  "local_time": "...",
  "current": {},
  "daily": {},
  "hourly": {},
  "units": {}
}
```

### AI Chat

```http
POST /api/chat
Content-Type: application/json
```

Request body:

```json
{
  "message": "What is the weather like in Patna?",
  "city": "Patna"
}
```

Response structure:

```json
{
  "answer": "AI-generated weather response"
}
```

### API Error Handling

| Status Code | Description |
|-------------|-------------|
| 200 | Successful request |
| 404 | City not found |
| 422 | Invalid request parameters |
| 429 | Application request rate limit exceeded |
| 502 | External weather or AI service unavailable |
| 503 | AI assistant not configured |

Full interactive API documentation:

[Explore Swagger UI](https://atmos-ai-backend.onrender.com/docs)

---

## 💻 Local Installation

### Prerequisites

- Python 3.11 or later
- Git
- Google Gemini API key
- Internet connection

### 1. Clone the Repository

```bash
git clone https://github.com/ayushk2263-lang/weather-assistant-adk.git
cd weather-assistant-adk
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Obtain a Gemini API key from:

[Google AI Studio](https://aistudio.google.com/apikey)

Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="your_api_key"
$env:GEMINI_MODEL="gemini-2.5-flash"
$env:ALLOW_ORIGINS="http://localhost:5500"
```

Linux or macOS:

```bash
export GEMINI_API_KEY="your_api_key"
export GEMINI_MODEL="gemini-2.5-flash"
export ALLOW_ORIGINS="http://localhost:5500"
```

Never commit API keys or other credentials to GitHub.

### 5. Start the Backend

```bash
python -m uvicorn app.fast_api_app:app --host 0.0.0.0 --port 8000
```

Backend:

```text
http://localhost:8000
```

API documentation:

```text
http://localhost:8000/docs
```

### 6. Configure the Frontend

For local development, update `frontend/config.js`:

```javascript
window.API_BASE = "http://localhost:8000";
```

### 7. Start the Frontend

Open another terminal in the repository directory:

```bash
python -m http.server 5500 --directory frontend
```

Visit:

```text
http://localhost:5500
```

Atmos AI should now be running locally.

---

## 🔑 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Google Gemini API credential | For AI chat |
| `GEMINI_MODEL` | Configured Gemini model | Optional |
| `ALLOW_ORIGINS` | Comma-separated allowed frontend origins | For cross-origin access |
| `PORT` | Backend server port supplied by hosting platform | Platform dependent |

Production CORS configuration:

```text
https://atmos-ai-iota.vercel.app,http://localhost:5500
```

---

## ☁️ Cloud Deployment

Atmos AI uses independent frontend and backend deployments.

```mermaid
flowchart LR
    G[GitHub Repository] --> V[Vercel]
    G --> R[Render]

    V --> F[Atmos AI Frontend]
    R --> B[Dockerized FastAPI Backend]

    F <-->|HTTPS| B

    B --> O[Open-Meteo]
    B --> A[Google Gemini]
```

### Backend — Render

| Configuration | Value |
|---------------|-------|
| Runtime | Docker |
| Branch | main |
| Region | Singapore |
| Root Directory | Repository root |
| Dockerfile | Dockerfile |
| Health Check | /health |
| Deployment | GitHub-based |

### Frontend — Vercel

| Configuration | Value |
|---------------|-------|
| Framework Preset | Other |
| Root Directory | frontend |
| Output Directory | . |
| Build Command | Not required |
| Deployment | GitHub-based |

Production frontend configuration:

```javascript
window.API_BASE = "https://atmos-ai-backend.onrender.com";
```

API credentials are stored in Render environment variables and are not exposed to the frontend.

---

## 🧪 Testing and Validation

The deployed application has undergone manual functional testing covering:

- [x] Backend health check
- [x] FastAPI startup
- [x] Swagger documentation
- [x] Docker deployment
- [x] Frontend deployment
- [x] Frontend-backend communication
- [x] City-based weather retrieval
- [x] Weather forecast visualization
- [x] Temperature unit conversion
- [x] Gemini assistant responses
- [x] Production CORS configuration
- [ ] Automated end-to-end regression testing
- [ ] Load and performance testing
- [ ] Extended production reliability testing

---

## 🛡️ Security and Engineering Practices

- Separation of frontend and backend responsibilities
- Server-side credential management
- Environment-based configuration
- HTTPS-enabled cloud deployment
- CORS origin restrictions
- Request input validation
- Application-level rate limiting
- External API request timeouts
- Exception logging
- Containerized backend deployment
- Independent frontend and backend release workflows

---

## ⚠️ Known Limitations

- Render free-tier instances may experience cold-start delays.
- External weather providers may temporarily rate-limit requests.
- Gemini responses depend on model availability and API quotas.
- Weather forecasts are estimates and should not be treated as guaranteed predictions.
- Agent sessions and request rate-limit state are currently maintained in memory.
- Long-term production reliability and high-concurrency performance have not yet been validated.

---

## 🔮 Future Enhancements

- [ ] TTL-based weather response caching
- [ ] Automatic weather provider failover
- [ ] Exponential backoff and retry handling
- [ ] Persistent conversational history
- [ ] User authentication and personalized dashboards
- [ ] Saved locations and favorite cities
- [ ] Severe weather alerts
- [ ] Air quality monitoring
- [ ] Interactive geographical weather maps
- [ ] Multilingual AI assistant
- [ ] Progressive Web App support
- [ ] Automated CI/CD testing
- [ ] Distributed rate limiting
- [ ] Production observability and analytics

---

## 🎯 Project Objectives

Atmos AI was developed to explore the practical integration of:

- Full-stack software engineering
- Agentic artificial intelligence
- Large language model integration
- RESTful API development
- Real-time external data processing
- Interactive data visualization
- Cloud-native application deployment
- Containerization
- Secure application configuration
- Modular software architecture

The project demonstrates how conventional weather services can be enhanced through intelligent conversational interfaces and modern web technologies.

---

## 🙏 Acknowledgements

- [Google Agent Development Kit](https://google.github.io/adk-docs/)
- [Google Gemini](https://ai.google.dev/)
- [Open-Meteo](https://open-meteo.com/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Docker](https://www.docker.com/)
- [Vercel](https://vercel.com/)
- [Render](https://render.com/)

---

## 👨‍💻 Developer

### Ayush Kumar

B.Tech Information Technology  
SASTRA Deemed University

Interested in Software Engineering, Backend Development, Artificial Intelligence and Full-Stack Application Development.

[![GitHub](https://img.shields.io/badge/GitHub-ayushk2263--lang-181717?style=for-the-badge&logo=github)](https://github.com/ayushk2263-lang)

---

<div align="center">

### 🌦️ Atmos AI

**Weather Intelligence. Powered by AI.**

Built with Python, Google ADK, Gemini and modern web technologies.

⭐ If you find this project useful, consider starring the repository.

[Live Demo](https://atmos-ai-iota.vercel.app/) · [API Documentation](https://atmos-ai-backend.onrender.com/docs) · [Source Code](https://github.com/ayushk2263-lang/weather-assistant-adk)

</div>
