"""
Configuration settings for the STT application.
Simple config - no classes, just variables and functions.
"""

import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).parent
UPLOADS_DIR = BASE_DIR / "uploads"
TRANSCRIPTS_DIR = BASE_DIR / "transcripts"

# Create directories if they don't exist
UPLOADS_DIR.mkdir(exist_ok=True)
TRANSCRIPTS_DIR.mkdir(exist_ok=True)

# Audio settings
SAMPLE_RATE = 16000
AUDIO_FORMAT = "wav"
CHUNK_DURATION = 30  # seconds
CHUNK_OVERLAP = 0.5  # seconds

# Supported file types
SUPPORTED_AUDIO = [".mp3", ".wav", ".m4a", ".ogg", ".flac"]
SUPPORTED_VIDEO = [".mp4", ".avi", ".mkv", ".mov", ".webm"]
SUPPORTED_FILES = SUPPORTED_AUDIO + SUPPORTED_VIDEO

# Whisper model options
WHISPER_MODELS = {
    "tiny": {
        "name": "tiny",
        "size": "75 MB",
        "vram": "~1 GB",
        "speed": "Fastest",
        "quality": "Basic",
        "description": "Quick drafts, weak hardware"
    },
    "base": {
        "name": "base", 
        "size": "142 MB",
        "vram": "~1 GB",
        "speed": "Very Fast",
        "quality": "Good",
        "description": "Basic quality transcription"
    },
    "small": {
        "name": "small",
        "size": "466 MB",
        "vram": "~2 GB",
        "speed": "Fast",
        "quality": "Better",
        "description": "Good balance of speed and quality"
    },
    "medium": {
        "name": "medium",
        "size": "1.5 GB",
        "vram": "~4 GB",
        "speed": "Medium",
        "quality": "High",
        "description": "High quality, recommended"
    },
    "large-v2": {
        "name": "large-v2",
        "size": "3 GB",
        "vram": "~6 GB",
        "speed": "Slow",
        "quality": "Excellent",
        "description": "Best quality transcription"
    },
    "large-v3": {
        "name": "large-v3",
        "size": "3 GB",
        "vram": "~6 GB",
        "speed": "Slow",
        "quality": "Excellent",
        "description": "Latest model, highest accuracy"
    }
}

# Default model
DEFAULT_MODEL = "small"

# Server settings
HOST = "0.0.0.0"
PORT = 8000
