# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import datetime
from zoneinfo import ZoneInfo

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types
import os



from app.weather import weather, locate

def get_weather(query: str) -> dict:
    """Get current weather and seven-day forecast for a city."""
    try: return weather(query)
    except Exception: return {"error": "Weather unavailable or city not found. Ask for clarification or retry."}

def get_current_time(query: str) -> str:
    """Get the current local time for a city."""
    try: return datetime.datetime.now(ZoneInfo(locate(query)["timezone"])).isoformat()
    except Exception: return "City timezone unavailable."

root_agent = Agent(
    name="root_agent",
    model=Gemini(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        api_key=os.getenv("GEMINI_API_KEY"),
        retry_options=types.HttpRetryOptions(attempts=3),
    ),

    instruction="You are a weather assistant. Use tools for all current weather, forecasts and local times. Never invent readings. Clarify ambiguous cities. Explain forecasts are estimates. Decline unrelated requests.",
    tools=[get_weather, get_current_time],
)

app = App(
    root_agent=root_agent,
    name="app",
)
