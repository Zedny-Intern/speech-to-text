"""
Audio processing utilities.
Convert, resample, and normalize audio files.
"""

import os
import subprocess
import tempfile
from pathlib import Path

# Check if ffmpeg is available
def check_ffmpeg():
    """Check if ffmpeg is installed."""
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def get_audio_duration(file_path):
    """Get duration of audio file in seconds."""
    try:
        result = subprocess.run(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(file_path)
            ],
            capture_output=True,
            text=True,
            check=True
        )
        return float(result.stdout.strip())
    except Exception as e:
        print(f"Error getting duration: {e}")
        return 0.0


def convert_to_wav(input_path, output_path=None, sample_rate=16000):
    """
    Convert any audio/video file to WAV format.
    - Extracts audio from video files
    - Resamples to specified sample rate
    - Converts to mono channel
    """
    input_path = Path(input_path)
    
    if output_path is None:
        output_path = input_path.with_suffix(".wav")
    else:
        output_path = Path(output_path)
    
    # ffmpeg command to convert to 16kHz mono WAV
    cmd = [
        "ffmpeg", "-y",  # Overwrite output
        "-i", str(input_path),
        "-vn",  # No video
        "-acodec", "pcm_s16le",  # 16-bit PCM
        "-ar", str(sample_rate),  # Sample rate
        "-ac", "1",  # Mono
        str(output_path)
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return str(output_path)
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg error: {e.stderr}")
        raise Exception(f"Failed to convert audio: {e.stderr}")


def normalize_audio(input_path, output_path=None):
    """
    Normalize audio volume using ffmpeg.
    Uses loudnorm filter for consistent volume levels.
    """
    input_path = Path(input_path)
    
    if output_path is None:
        # Create temp file for normalized audio
        output_path = input_path.parent / f"normalized_{input_path.name}"
    
    cmd = [
        "ffmpeg", "-y",
        "-i", str(input_path),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", "16000",
        "-ac", "1",
        str(output_path)
    ]
    
    try:
        subprocess.run(cmd, capture_output=True, text=True, check=True)
        return str(output_path)
    except subprocess.CalledProcessError as e:
        print(f"Normalization error: {e.stderr}")
        # Return original if normalization fails
        return str(input_path)


def prepare_audio(input_path, output_dir):
    """
    Full audio preparation pipeline:
    1. Convert to WAV (16kHz mono)
    2. Normalize volume
    Returns path to processed audio file.
    """
    input_path = Path(input_path)
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)
    
    # Step 1: Convert to WAV
    wav_path = output_dir / f"{input_path.stem}_converted.wav"
    convert_to_wav(input_path, wav_path)
    
    # Step 2: Normalize (optional, can be slow)
    # For now, skip normalization to keep it fast
    # normalized_path = normalize_audio(wav_path)
    
    return str(wav_path)
