"""
Transcription service.
Handle the full transcription pipeline.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))
from utils.model_loader import load_model
from utils.chunker import split_audio, cleanup_chunks
from utils.audio_processing import prepare_audio
from utils.file_manager import save_transcript
from config import UPLOADS_DIR


def transcribe_audio(audio_path, model_name="small", language=None):
    """
    Transcribe a single audio file.
    
    Args:
        audio_path: Path to audio file
        model_name: Whisper model to use
        language: Optional language code (None for auto-detect)
    
    Returns:
        Dictionary with transcription results
    """
    # Load model
    model = load_model(model_name)
    
    # Transcribe
    segments, info = model.transcribe(
        audio_path,
        language=language,  # None = auto-detect
        beam_size=5,
        word_timestamps=True,
        condition_on_previous_text=True
    )
    
    # Collect results
    full_text = ""
    all_segments = []
    
    for segment in segments:
        full_text += segment.text
        all_segments.append({
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip()
        })
    
    return {
        "text": full_text.strip(),
        "segments": all_segments,
        "language": info.language,
        "language_probability": round(info.language_probability, 3),
        "duration": round(info.duration, 2)
    }


def transcribe_file(file_path, request_id, model_name="small", language=None):
    """
    Full transcription pipeline for a file.
    
    1. Prepare audio (convert to WAV)
    2. Split into chunks if needed
    3. Transcribe each chunk
    4. Merge results
    5. Save transcript
    
    Args:
        file_path: Path to input audio/video file
        request_id: Unique request ID
        model_name: Whisper model to use
        language: Optional language code
    
    Returns:
        Dictionary with full transcription results
    """
    file_path = Path(file_path)
    
    # Create working directory
    work_dir = UPLOADS_DIR / request_id / "work"
    work_dir.mkdir(exist_ok=True)
    
    # Step 1: Prepare audio
    print(f"Preparing audio: {file_path}")
    prepared_path = prepare_audio(file_path, work_dir)
    
    # Step 2: Split into chunks
    print("Splitting audio into chunks...")
    chunks = split_audio(prepared_path, work_dir / "chunks")
    
    if not chunks:
        raise Exception("Failed to process audio file")
    
    # Step 3: Transcribe each chunk
    print(f"Transcribing {len(chunks)} chunks with model: {model_name}")
    model = load_model(model_name)
    
    all_text = ""
    all_segments = []
    detected_language = None
    
    for i, chunk in enumerate(chunks):
        print(f"Transcribing chunk {i+1}/{len(chunks)}...")
        
        try:
            segments, info = model.transcribe(
                chunk["path"],
                language=language,
                beam_size=5,
                word_timestamps=True
            )
            
            if detected_language is None:
                detected_language = info.language
            
            # Adjust timestamps based on chunk start time
            for segment in segments:
                adjusted_start = chunk["start"] + segment.start
                adjusted_end = chunk["start"] + segment.end
                
                all_text += segment.text
                all_segments.append({
                    "start": round(adjusted_start, 2),
                    "end": round(adjusted_end, 2),
                    "text": segment.text.strip()
                })
        except Exception as e:
            print(f"Error transcribing chunk {i}: {e}")
    
    # Step 4: Clean up text
    final_text = all_text.strip()
    
    # Step 5: Save transcript
    transcript_path = save_transcript(final_text, request_id)
    print(f"Transcript saved: {transcript_path}")
    
    # Clean up chunk files
    cleanup_chunks(chunks)
    
    return {
        "request_id": request_id,
        "text": final_text,
        "segments": all_segments,
        "language": detected_language,
        "model": model_name,
        "transcript_path": transcript_path
    }
