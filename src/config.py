"""Configuration and constants."""
import os
from pathlib import Path
from dotenv import load_dotenv
from pydantic import BaseSettings

load_dotenv()

class Settings(BaseSettings):
    """Application settings."""
    
    # API
    anthropic_api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
    
    # Pipeline
    batch_size: int = int(os.getenv("BATCH_SIZE", "10"))
    max_retries: int = int(os.getenv("MAX_RETRIES", "3"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    
    # Paths
    project_root: Path = Path(__file__).parent.parent
    outputs_dir: Path = project_root / "outputs"
    logs_dir: Path = project_root / ".process_logs"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()

# Ensure directories exist
settings.outputs_dir.mkdir(exist_ok=True)
settings.logs_dir.mkdir(exist_ok=True)
