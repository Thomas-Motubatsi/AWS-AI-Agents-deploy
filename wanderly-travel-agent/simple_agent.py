# ============================================================
# Phase 1: The Simplest Possible Agent (Using Gemini)
# ============================================================

import os
from strands import Agent
# Import the Gemini model provider
from strands.models.gemini import GeminiModel 

def require_gemini_key():
    key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or os.getenv("AI_API_KEY")
    if not key:
        raise EnvironmentError(
            "No Gemini API key found. Set GEMINI_API_KEY, GOOGLE_API_KEY, or AI_API_KEY in your environment."
        )
    os.environ["GEMINI_API_KEY"] = key

require_gemini_key()

# Initialize the Gemini Model
model = GeminiModel(model_id="gemini-2.5-flash")

# If you need a different model, uncomment and update this line:
# model = GeminiModel(model_id="gemini-2.5-flash")

agent = Agent(
    model=model,
    system_prompt="""You are Wanderly, a friendly travel assistant. Help users plan trips, 
find local gems, and navigate destinations. Be practical, culturally aware, and concise. 
Never make bookings or guarantee prices—recommend verifying with official sources."""
)

response = agent("First time in Cape Town, here until next Monday. What do locals recommend that tourists usually miss?")
print(response)