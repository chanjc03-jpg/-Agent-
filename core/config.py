import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # LLM Settings
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-openai-api-key")
    DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-4o-mini")
    
    # Multimodal APIs (Placeholders)
    MIDJOURNEY_API_KEY = os.getenv("MIDJOURNEY_API_KEY", "your-mj-api-key")
    RUNWAY_API_KEY = os.getenv("RUNWAY_API_KEY", "your-runway-api-key")
    
    # System Settings
    MAX_REVISIONS = int(os.getenv("MAX_REVISIONS", "3"))

config = Config()
