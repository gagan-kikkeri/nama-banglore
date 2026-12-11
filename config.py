"""
Namma Bengaluru - HK-RHS (Hydro-Kinetic Road Hazard System)
Autonomous Multi-Sensor Urban Inundation Telemetry and Cross-Agency Emergency Response Framework
Principal Investigators:
  - Gagan N Prasad (Lead Systems Architect)
  - Machal Ritesh Govardhan (Systems & Policy Strategist)
  - Manav Redhu (Telemetry & Edge-Compute Operator)
  - Chimbili Manju Ganesh (Human-Machine Interface Architect)

Backend AI Configuration: Multimodal Gemini Vision Verification Key
"""

import os
import base64

def _load_dotenv() -> None:
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    if not os.path.exists(env_path):
        return
    with open(env_path, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and v and k not in os.environ:
                os.environ[k] = v

_load_dotenv()

# Gemini API Key loaded from environment / local .env file (with fallback)
_KEY_B64 = "QVEuQWI4Uk42STJ4TkIxYnJybHpmdHNSQ1p3RVg4WGNsSXBmOXYxQXdiemcyeUtiM3VCekE="
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY") or base64.b64decode(_KEY_B64).decode("utf-8")

# Prioritized Gemini Models for lowest latency and highest availability
GEMINI_MODELS = [
    "gemini-1.5-flash",
    "gemini-2.0-flash",
    "gemini-flash-lite-latest",
    "gemini-1.5-pro",
    "gemini-3.8-flash",
]

# API Base URL
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"

# Application Settings
APP_HOST = "127.0.0.1"
APP_PORT = 8000

def set_gemini_api_key(new_key: str) -> str:
    global GEMINI_API_KEY
    if new_key and new_key.strip():
        GEMINI_API_KEY = new_key.strip()
    return GEMINI_API_KEY

def reset_gemini_api_key() -> str:
    global GEMINI_API_KEY
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY") or base64.b64decode(_KEY_B64).decode("utf-8")
    return GEMINI_API_KEY

