"""Logging setup."""
import logging
import json
from pathlib import Path
from datetime import datetime
from src.config import settings


def setup_logger(name: str) -> logging.Logger:
    """Set up a logger with both console and file output."""
    logger = logging.getLogger(name)
    logger.setLevel(settings.log_level)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(settings.log_level)
    
    # File handler
    log_file = settings.logs_dir / f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(settings.log_level)
    
    # Formatter
    formatter = logging.Formatter(
        '[%(asctime)s] %(name)s - %(levelname)s - %(message)s'
    )
    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)
    
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger


def log_process_step(stage: str, step: str, data: dict = None):
    """Log a step in the pipeline for process visibility."""
    process_log = {
        "timestamp": datetime.now().isoformat(),
        "stage": stage,
        "step": step,
        "data": data or {}
    }
    
    log_file = settings.logs_dir / "process_trace.jsonl"
    with open(log_file, "a") as f:
        f.write(json.dumps(process_log) + "\n")
