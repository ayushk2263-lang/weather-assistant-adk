
# Atmos AI — Intelligent Weather Assistant

An AI-powered weather intelligence platform combining real-time weather data, interactive forecasts, conversational AI, and a resilient multi-provider backend.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)

## Live Demo

- **Live Application:** [Atmos AI](https://atmos-ai-iota.vercel.app/)
- **Backend Health:** [Health Endpoint](https://atmos-ai-backend.onrender.com/health)
- **API Documentation:** [Swagger UI](https://atmos-ai-backend.onrender.com/docs)
- **Developer Portfolio:** [Ayush Kumar](https://ayush-portfolio-silk-ten.vercel.app/)

---

## Overview

Atmos AI is a full-stack weather intelligence application designed to make weather information accessible, interactive, and actionable.

The platform integrates external weather services with Google's Agent Development Kit (ADK) and Gemini to provide location-aware forecasts and conversational weather assistance.

Its backend incorporates automatic provider failover, response caching, retry mechanisms, and rate-limit handling to improve service availability when external dependencies encounter failures.

---

## Key Features

### Weather Intelligence

- Global city-based weather search
- Current temperature and apparent temperature
- Humidity and precipitation information
- Wind speed and direction
- Sunrise and sunset timings
- Hourly weather forecasts
- Up to seven-day weather forecasts
- Interactive temperature and precipitation visualizations
- Location-specific timezone information

### Conversational AI Assistant

- Natural-language weather queries
- Location-aware weather assistance
- AI-generated weather explanations
- Contextual travel and outdoor activity suggestions
- Integration with Google Gemini and ADK
- On-demand weather information retrieval

### Backend Reliability

- Dual weather provider architecture
- Automatic fallback between weather providers
- Ten-minute in-memory weather response caching
- Bounded cache size
- Retry handling for temporary provider failures
- Rate-limit cooldown mechanism
- HTTP error handling
- Normalized response format across weather providers
- Backend health monitoring

### User Experience

- Modern weather dashboard
- Responsive frontend
- Dynamic weather visualizations
- Interactive AI assistant
- Loading and error handling
- Retention of previous readings when a new request fails

---

## System Architecture

```mermaid
flowchart TD
    U[User] --> F[Weather Dashboard]
    F --> B[FastAPI Backend]
    B --> W[Weather Service]
    W --> C{Fresh Cached Data?}
    C -->|Yes| R[Return Weather Data]
    C -->|No| O[Open-Meteo API]
    O -->|Success| S[Normalize and Cache Response]
    O -->|Unavailable or Rate Limited| A[WeatherAPI Backup]
    A -->|Success| S
    A -->|Failure| E[Graceful Error Response]
    S --> R
    R --> F
    B --> G[Google ADK Agent]
    G --> M[Gemini]
    G --> W
    M --> G
    G --> B
```

The application follows a decoupled client-server architecture, with independently deployed frontend and backend services.

---

## Multi-Provider Weather Architecture

Atmos AI integrates two weather providers to reduce dependency on a single external service.

| Provider | Role | Forecast Coverage |
|----------|------|-------------------|
| Open-Meteo | Primary provider | Up to 7 days |
| WeatherAPI.com | Secondary provider | Up to 3 days on the free plan |

### Automatic Failover

When the primary provider fails or becomes rate limited, the backend automatically attempts to retrieve weather information from the secondary provider.

Weather responses are normalized into a common structure so that the existing dashboard can consume data from either service.

### Response Caching

Successful weather responses are cached in memory for ten minutes.

The caching mechanism:

- Reduces duplicate external API requests.
- Improves response speed for frequently searched cities.
- Reduces unnecessary provider quota consumption.
- Limits cache growth through bounded storage.

### Rate-Limit Handling

When Open-Meteo returns HTTP 429, the backend temporarily suspends requests to the primary provider and uses the backup provider.

This helps prevent repeated requests to an already rate-limited service.

### Retry Mechanism

Temporary network failures and selected upstream server errors are retried with a bounded retry policy.

Immediate retries are avoided for rate-limited requests.

---

## Technology Stack

| Layer | Technologies |
|-------|-------------|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, FastAPI |
| AI Framework | Google Agent Development Kit |
| Large Language Model | Google Gemini |
| Primary Weather API | Open-Meteo |
| Secondary Weather API | WeatherAPI.com |
| Data Exchange | REST API, JSON |
| Caching | Bounded in-memory cache |
| Containerization | Docker |
| Frontend Hosting | Vercel |
| Backend Hosting | Render |
| Version Control | Git, GitHub |

---

## API Reference

### Health Check

```http
GET /health
```

Returns backend status and whether the AI configuration is present.

Example response:

```json
{
  "status": "ok",
  "ai_configured": true
}
```

### Retrieve Weather Information

```http
GET /api/weather?city=London
```

Returns:

- Location and timezone
- Current weather conditions
- Hourly forecast
- Daily forecast
- Weather measurement units
- Active weather provider
- Cache status

Example response excerpt:

```json
{
  "location": "London, United Kingdom",
  "provider": "WeatherAPI",
  "cached": false
}
```

### Conversational Weather Assistant

```http
POST /api/chat
```

Example request:

```json
{
  "message": "Will I need an umbrella tomorrow?",
  "city": "London"
}
```

Interactive API documentation is available through [Swagger UI](https://atmos-ai-backend.onrender.com/docs).

---

## Local Development

### 1. Clone the Repository

```bash
git clone https://github.com/ayushk2263-lang/weather-assistant-adk.git
cd weather-assistant-adk
```

### 2. Configure Environment Variables

Create a `.env` file for local configuration.

```env
GEMINI_API_KEY=your_gemini_api_key
WEATHER_API_KEY=your_weatherapi_key
ALLOW_ORIGINS=http://localhost:5500
```

Obtain API keys from:

- [Google AI Studio](https://aistudio.google.com/)
- [WeatherAPI.com](https://www.weatherapi.com/)

Open-Meteo's public weather API does not require an API key for eligible non-commercial use.

### 3. Build and Run the Backend

Using Docker:

```bash
docker build -t atmos-ai .
docker run --env-file .env -e PORT=10000 -p 10000:10000 atmos-ai
```

Backend health endpoint:

```text
http://localhost:10000/health
```

### 4. Run the Frontend

Open the frontend directory using a local development server, such as VS Code Live Server.

Configure the frontend API base URL to point to the locally running backend.

### Security Note

Never commit API keys or `.env` files to GitHub. Production credentials should be configured through the hosting platform's environment variables.

---

## Deployment

### Frontend — Vercel

The frontend is deployed independently on Vercel and communicates with the backend using REST APIs.

### Backend — Render

The FastAPI backend is deployed on Render using Docker.

Production environment variables are managed through Render's environment configuration.

The backend provides health monitoring and interactive API documentation.

---

## Engineering Highlights

- Decoupled frontend and backend architecture
- Integration of multiple external APIs
- Fault-tolerant weather provider selection
- Graceful degradation during upstream failures
- Bounded response caching
- Rate-limit-aware request handling
- Consistent API response contracts
- Environment-based credential management
- Containerized cloud deployment
- Conversational AI integration with tool-based weather retrieval

---

## Current Limitations

- WeatherAPI's free plan provides a three-day forecast, whereas Open-Meteo provides up to seven days.
- In-memory cache entries are cleared when the backend restarts.
- Weather condition normalization may not cover every provider-specific condition.
- Free-tier backend hosting may introduce occasional cold-start latency.
- Weather availability and accuracy depend on external providers.

---

## Future Improvements

- Persistent caching using Redis
- More comprehensive weather-condition normalization
- Provider status indicators on the dashboard
- Single-flight request deduplication
- Automated failover and caching tests
- Structured logging and observability
- Air quality monitoring
- Severe weather alerts
- Progressive Web App support
- Geolocation-based weather detection

---

## Acknowledgements

- [Open-Meteo](https://open-meteo.com/) — Primary weather data
- [WeatherAPI.com](https://www.weatherapi.com/) — Secondary weather data
- [Google Gemini](https://ai.google.dev/) — Generative AI capabilities
- [Google ADK](https://google.github.io/adk-docs/) — AI agent development
- [FastAPI](https://fastapi.tiangolo.com/) — Backend framework
- [Vercel](https://vercel.com/) — Frontend hosting
- [Render](https://render.com/) — Backend hosting

---

## Developer

**Ayush Kumar**

B.Tech — Information Technology  
SASTRA Deemed University

- [GitHub](https://github.com/ayushk2263-lang)
- [LinkedIn](https://www.linkedin.com/in/ayush-kumar-104546350/)
- [Portfolio](https://ayush-portfolio-silk-ten.vercel.app/)

---

Built to explore the intersection of software engineering,
cloud computing, distributed system reliability, and
AI-powered applications.
