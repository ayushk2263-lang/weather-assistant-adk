
# 🌦️ Atmos AI — Intelligent Weather Assistant

An AI-powered weather intelligence platform combining real-time weather data, interactive forecasts, conversational AI, and a resilient multi-provider backend.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)

---

## 🚀 Live Demo

| Resource | Link |
|----------|------|
| 🌐 Live Application | [Launch Atmos AI](https://atmos-ai-iota.vercel.app/) |
| 💚 Backend Health | [Check Status](https://atmos-ai-backend.onrender.com/health) |
| 📘 API Documentation | [Swagger UI](https://atmos-ai-backend.onrender.com/docs) |
| 👨‍💻 Developer Portfolio | [Visit Portfolio](https://ayush-portfolio-silk-ten.vercel.app/) |

---

## 📖 Overview

Atmos AI is a full-stack weather intelligence application designed to make weather information accessible, interactive, and actionable.

Built using FastAPI, Google Agent Development Kit (ADK), and Gemini, the platform combines global weather information with conversational AI to deliver location-aware forecasts and personalized weather assistance.

The backend incorporates automatic provider failover, response caching, retry mechanisms, and rate-limit handling to improve reliability during external API failures.

---

## ✨ Key Features

### 🌍 Weather Intelligence

- Global city-based weather search
- 🌡️ Current and apparent temperature
- 💧 Humidity and precipitation information
- 💨 Wind speed and direction
- 🌅 Sunrise and sunset timings
- 🕒 Hourly weather forecasts
- 📅 Up to seven-day weather forecasts
- 📈 Interactive temperature and precipitation charts
- 🌐 Location-specific timezone information

### 🤖 AI-Powered Weather Assistant

- Natural-language weather queries
- Location-aware conversational assistance
- AI-generated weather explanations
- Contextual travel and outdoor activity suggestions
- Google Gemini and ADK integration
- On-demand weather information retrieval

### 🛡️ Backend Reliability

- 🔄 Automatic weather provider failover
- ⚡ Ten-minute response caching
- 📦 Bounded in-memory cache
- 🚦 Rate-limit-aware request handling
- 🔁 Automatic retries for temporary failures
- 🔗 Consistent API response structure
- 💚 Backend health endpoint
- 🔐 Secure API key management

### 🎨 User Experience

- Modern, responsive weather dashboard
- Dynamic weather visualizations
- Interactive AI chat interface
- Loading states and error handling
- Retention of previous readings during failed requests

---

---

## 📸 Screenshots

### 🌤️ Weather Dashboard
<img width="1737" height="912" alt="image" src="https://github.com/user-attachments/assets/d8599964-2c32-4a4b-84c5-29d53a4c10fe" />


### 📊 Weather Analytics & Forecasts
<img width="1572" height="894" alt="image" src="https://github.com/user-attachments/assets/526b39b9-0a5a-49ab-ad46-386fe417ac88" />


### 🤖 AI-Powered Weather Assistant
<img width="554" height="843" alt="image" src="https://github.com/user-attachments/assets/775b6330-752f-4a9b-8333-77ac8e46e463" />

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User] --> F[Weather Dashboard - Vercel]
    F --> B[FastAPI Backend - Render]
    B --> W[Weather Service]
    W --> C{Fresh Cached Data?}
    C -->|Yes| R[Return Weather Data]
    C -->|No| O[Open-Meteo API]
    O -->|Success| S[Normalize and Cache]
    O -->|Failure or Rate Limit| A[WeatherAPI Backup]
    A -->|Success| S
    A -->|Failure| E[Graceful Error Handling]
    S --> R
    R --> F
    B --> G[Google ADK Agent]
    G --> M[Gemini LLM]
    G --> W
    M --> G
    G --> B
```

Atmos AI follows a decoupled client-server architecture, with independently deployed frontend and backend services.

---

## 🔄 Multi-Provider Weather Architecture

Unlike applications that rely exclusively on a single weather API, Atmos AI integrates two independent providers.

| Weather Provider | Role | Forecast Coverage |
|------------------|------|-------------------|
| 🌦️ Open-Meteo | Primary provider | Up to 7 days |
| 🌍 WeatherAPI.com | Backup provider | Up to 3 days on free plan |

### 🔀 Automatic Failover

When the primary provider becomes unavailable or rate limited, Atmos AI automatically attempts to retrieve weather information from the secondary provider.

Both providers are normalized into a common response format, allowing the frontend to consume their data through a consistent API contract.

### ⚡ Intelligent Response Caching

Successful weather responses are cached in memory for ten minutes.

Benefits include:

- Reduced duplicate API requests
- Faster responses for frequently searched cities
- Lower external API quota consumption
- Bounded memory usage through cache eviction

### 🚦 Rate-Limit Handling

When Open-Meteo returns HTTP 429, the backend temporarily suspends requests to the primary provider and switches to WeatherAPI.

This prevents continuous requests to an already rate-limited service.

### 🔁 Retry Mechanism

Temporary network failures and selected upstream server errors are handled through bounded retries.

Rate-limited requests are not retried immediately.

---

## 🛠️ Technology Stack

| Layer | Technologies |
|-------|-------------|
| 🎨 Frontend | HTML5, CSS3, JavaScript |
| ⚙️ Backend | Python, FastAPI |
| 🤖 AI Framework | Google Agent Development Kit |
| 🧠 Language Model | Google Gemini |
| 🌦️ Weather Provider | Open-Meteo |
| 🌍 Backup Provider | WeatherAPI.com |
| 🔗 API Architecture | REST, JSON |
| ⚡ Caching | In-memory cache |
| 📦 Containerization | Docker |
| ▲ Frontend Hosting | Vercel |
| ☁️ Backend Hosting | Render |
| 🗂️ Version Control | Git, GitHub |

---

## 📡 API Reference

### 💚 Health Check

```http
GET /health
```

Returns backend availability and AI configuration status.

```json
{
  "status": "ok",
  "ai_configured": true
}
```

### 🌦️ Weather Information

```http
GET /api/weather?city=London
```

Returns:

- Location and timezone
- Current weather conditions
- Hourly forecast
- Daily forecast
- Measurement units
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

### 💬 AI Weather Assistant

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

Explore the complete API through [Swagger Documentation](https://atmos-ai-backend.onrender.com/docs).

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/ayushk2263-lang/weather-assistant-adk.git
cd weather-assistant-adk
```

### 2️⃣ Configure Environment Variables

Create a `.env` file for local development.

```env
GEMINI_API_KEY=your_gemini_api_key
WEATHER_API_KEY=your_weatherapi_key
ALLOW_ORIGINS=http://localhost:5500
```

Obtain your API keys from:

- 🤖 [Google AI Studio](https://aistudio.google.com/)
- 🌍 [WeatherAPI.com](https://www.weatherapi.com/)

Open-Meteo's public API does not require an API key for eligible non-commercial use.

### 3️⃣ Build and Run the Backend

Using Docker:

```bash
docker build -t atmos-ai .
docker run --env-file .env -e PORT=10000 -p 10000:10000 atmos-ai
```

Access the local health endpoint:

```text
http://localhost:10000/health
```

### 4️⃣ Run the Frontend

- Open the frontend directory in VS Code.
- Start a local development server using Live Server.
- Configure the API base URL to point to the local backend.

---

## 🔐 Security

- Server-side API key management
- Environment-based configuration
- Configurable CORS policy
- API request rate limiting
- Input validation
- Bounded cache storage
- Sanitized provider error messages

Sensitive credentials should never be committed to GitHub or exposed through frontend code.

---

## ☁️ Cloud Deployment

| Component | Platform | Deployment |
|-----------|----------|------------|
| 🎨 Frontend | Vercel | Static web application |
| ⚙️ Backend | Render | Dockerized FastAPI service |
| 🤖 AI Assistant | Google Gemini | External AI service |
| 🌦️ Weather Data | Open-Meteo and WeatherAPI | External REST APIs |

The frontend and backend are deployed independently, allowing backend reliability improvements without requiring frontend redeployment.

---

## 💡 Engineering Highlights

- 🏗️ Decoupled client-server architecture
- 🔄 Fault-tolerant external API integration
- 🛡️ Graceful degradation during provider failures
- ⚡ Performance optimization through caching
- 🚦 Rate-limit-aware request handling
- 🔗 Consistent API response contracts
- 📦 Containerized cloud deployment
- 🤖 Tool-based conversational AI
- 🔐 Secure configuration management

---

## ⚠️ Current Limitations

- WeatherAPI's free plan provides three-day forecasts.
- In-memory cache entries are cleared during backend restarts.
- Some provider-specific weather conditions require further normalization.
- Free-tier hosting may introduce occasional cold-start latency.
- Weather data availability depends on external services.

---

## 🗺️ Future Roadmap

- [ ] Persistent caching using Redis
- [ ] Comprehensive weather condition normalization
- [ ] Live provider status indicators
- [ ] Concurrent request deduplication
- [ ] Automated failover and caching tests
- [ ] Advanced logging and observability
- [ ] Air quality monitoring
- [ ] Severe weather notifications
- [ ] Geolocation-based weather detection
- [ ] Progressive Web App support

---

## 🙏 Acknowledgements

- [Open-Meteo](https://open-meteo.com/) — Primary weather data
- [WeatherAPI.com](https://www.weatherapi.com/) — Backup weather data
- [Google Gemini](https://ai.google.dev/) — Generative AI
- [Google ADK](https://google.github.io/adk-docs/) — Agent development
- [FastAPI](https://fastapi.tiangolo.com/) — Backend framework
- [Vercel](https://vercel.com/) — Frontend deployment
- [Render](https://render.com/) — Backend deployment

---

## 👨‍💻 Developer

### Ayush Kumar

🎓 B.Tech — Information Technology  
🏫 SASTRA Deemed University

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ayushk2263-lang)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ayush-kumar-104546350/)
[![Portfolio](https://img.shields.io/badge/Portfolio-6366F1?style=for-the-badge&logo=vercel&logoColor=white)](https://ayush-portfolio-silk-ten.vercel.app/)

---

⭐ If you find this project useful, consider starring the repository.

**Built with curiosity, engineering principles, and a passion for reliable software.**
