"""
Audio chunking utilities.
Split long audio files into smaller chunks for processing.
"""

import subprocess
from pathlib import Path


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
    except Exception:
        return 0.0


def split_audio(input_path, output_dir, chunk_duration=30, overlap=0.5):
    """
    Split audio file into chunks.
    
    Args:
        input_path: Path to input audio file
        output_dir: Directory to save chunks
        chunk_duration: Duration of each chunk in seconds
        overlap: Overlap between chunks in seconds
    
    Returns:
        List of chunk file paths with their start times
    """
    input_path = Path(input_path)
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)
    
    # Get total duration
    total_duration = get_audio_duration(input_path)
    
    if total_duration == 0:
        return []
    
    # If audio is shorter than chunk duration, return as single chunk
    if total_duration <= chunk_duration:
        return [{"path": str(input_path), "start": 0.0, "end": total_duration}]
    
    chunks = []
    start_time = 0.0
    chunk_index = 0
    
    while start_time < total_duration:
        end_time = min(start_time + chunk_duration, total_duration)
        
        # Output chunk filename
        chunk_filename = f"chunk_{chunk_index:04d}.wav"
        chunk_path = output_dir / chunk_filename
        
        # Use ffmpeg to extract chunk
        cmd = [
            "ffmpeg", "-y",
            "-i", str(input_path),
            "-ss", str(start_time),
            "-t", str(chunk_duration),
            "-acodec", "pcm_s16le",
            "-ar", "16000",
            "-ac", "1",
            str(chunk_path)
        ]
        
        try:
            subprocess.run(cmd, capture_output=True, check=True)
            chunks.append({
                "path": str(chunk_path),
                "start": start_time,
                "end": end_time
            })
        except subprocess.CalledProcessError as e:
            print(f"Error creating chunk {chunk_index}: {e}")
        
        # Move to next chunk with overlap
        start_time = end_time - overlap
        chunk_index += 1
        
        # Prevent infinite loop
        if start_time >= total_duration - overlap:
            break
    
    return chunks


def cleanup_chunks(chunks):
    """Delete temporary chunk files."""
    for chunk in chunks:
        try:
            Path(chunk["path"]).unlink(missing_ok=True)
        except Exception as e:
            print(f"Error deleting chunk: {e}")
