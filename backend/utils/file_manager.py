"""
File management utilities.
Handle uploads, transcripts, and cleanup.
"""

import os
import uuid
import shutil
from pathlib import Path
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent))
from config import UPLOADS_DIR, TRANSCRIPTS_DIR, SUPPORTED_FILES


def generate_request_id():
    """Generate a unique request ID."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    unique_id = uuid.uuid4().hex[:8]
    return f"{timestamp}_{unique_id}"


def validate_file_type(filename):
    """Check if file type is supported."""
    ext = Path(filename).suffix.lower()
    return ext in SUPPORTED_FILES


def save_upload(file_content, original_filename, request_id):
    """
    Save uploaded file to uploads directory.
    Returns the saved file path.
    """
    # Create request-specific folder
    request_dir = UPLOADS_DIR / request_id
    request_dir.mkdir(exist_ok=True)
    
    # Keep original extension
    ext = Path(original_filename).suffix
    save_path = request_dir / f"input{ext}"
    
    # Write file
    with open(save_path, "wb") as f:
        f.write(file_content)
    
    return str(save_path)


def save_transcript(text, request_id, filename=None):
    """
    Save transcription to transcripts directory.
    Returns the saved file path.
    """
    if filename is None:
        filename = f"transcript_{request_id}.txt"
    
    save_path = TRANSCRIPTS_DIR / filename
    
    with open(save_path, "w", encoding="utf-8") as f:
        f.write(text)
    
    return str(save_path)


def get_transcript_path(request_id):
    """Get path to transcript file for a request."""
    filename = f"transcript_{request_id}.txt"
    path = TRANSCRIPTS_DIR / filename
    
    if path.exists():
        return str(path)
    return None


def read_transcript(request_id):
    """Read transcript content for a request."""
    path = get_transcript_path(request_id)
    if path:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return None


def cleanup_request(request_id):
    """Clean up all files for a request."""
    # Clean uploads
    request_dir = UPLOADS_DIR / request_id
    if request_dir.exists():
        shutil.rmtree(request_dir)
    
    # Clean transcript (optional - might want to keep)
    # transcript_path = TRANSCRIPTS_DIR / f"transcript_{request_id}.txt"
    # if transcript_path.exists():
    #     transcript_path.unlink()


def list_transcripts():
    """List all available transcripts."""
    transcripts = []
    for file in TRANSCRIPTS_DIR.glob("transcript_*.txt"):
        request_id = file.stem.replace("transcript_", "")
        transcripts.append({
            "request_id": request_id,
            "filename": file.name,
            "created": datetime.fromtimestamp(file.stat().st_mtime).isoformat()
        })
    return sorted(transcripts, key=lambda x: x["created"], reverse=True)
