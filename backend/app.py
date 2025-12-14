"""
FastAPI Speech-to-Text Application
Simple, clean backend for audio transcription using Faster Whisper.
"""

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
import uvicorn

from config import HOST, PORT, WHISPER_MODELS, DEFAULT_MODEL, SUPPORTED_FILES
from utils.file_manager import (
    generate_request_id,
    validate_file_type,
    save_upload,
    get_transcript_path,
    read_transcript,
    list_transcripts
)
from utils.model_loader import get_model_info, load_model, get_device
from services.transcriber import transcribe_file

# Create FastAPI app
app = FastAPI(
    title="Speech-to-Text API",
    description="Multilingual Arabic-English transcription using Faster Whisper",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============ ENDPOINTS ============

@app.get("/")
def root():
    """Root endpoint - API info."""
    return {
        "name": "Speech-to-Text API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }


@app.get("/status")
def status():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "device": get_device(),
        "models_available": list(WHISPER_MODELS.keys())
    }


@app.get("/models")
def get_models():
    """Get available Whisper models and their info."""
    return get_model_info()


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Upload an audio or video file.
    Returns a request_id for transcription.
    """
    # Validate file type
    if not validate_file_type(file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Supported: {SUPPORTED_FILES}"
        )
    
    # Generate request ID
    request_id = generate_request_id()
    
    # Save file
    content = await file.read()
    file_path = save_upload(content, file.filename, request_id)
    
    return {
        "request_id": request_id,
        "filename": file.filename,
        "file_path": file_path,
        "message": "File uploaded successfully. Use /transcribe to process."
    }


@app.post("/transcribe")
async def transcribe(
    file: UploadFile = File(...),
    model: str = Form(default=DEFAULT_MODEL)
):
    """
    Upload and transcribe an audio/video file.
    
    - file: Audio or video file (mp3, wav, mp4, etc.)
    - model: Whisper model (tiny, base, small, medium, large-v2, large-v3)
    """
    # Validate file type
    if not validate_file_type(file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Supported: {SUPPORTED_FILES}"
        )
    
    # Validate model
    if model not in WHISPER_MODELS:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown model: {model}. Available: {list(WHISPER_MODELS.keys())}"
        )
    
    # Generate request ID
    request_id = generate_request_id()
    
    try:
        # Save uploaded file
        content = await file.read()
        file_path = save_upload(content, file.filename, request_id)
        
        # Transcribe
        result = transcribe_file(file_path, request_id, model_name=model)
        
        return {
            "success": True,
            "request_id": request_id,
            "model": model,
            "text": result["text"],
            "segments": result["segments"],
            "language": result["language"]
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Transcription failed: {str(e)}"
        )


@app.post("/transcribe-recorded")
async def transcribe_recorded(
    audio_data: bytes = File(...),
    model: str = Form(default=DEFAULT_MODEL)
):
    """
    Transcribe audio recorded from microphone.
    Expects raw audio data (WAV blob).
    """
    if model not in WHISPER_MODELS:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown model: {model}. Available: {list(WHISPER_MODELS.keys())}"
        )
    
    request_id = generate_request_id()
    
    try:
        # Save recorded audio
        file_path = save_upload(audio_data, "recording.wav", request_id)
        
        # Transcribe
        result = transcribe_file(file_path, request_id, model_name=model)
        
        return {
            "success": True,
            "request_id": request_id,
            "model": model,
            "text": result["text"],
            "segments": result["segments"],
            "language": result["language"]
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Transcription failed: {str(e)}"
        )


@app.get("/download/{request_id}")
def download_transcript(request_id: str):
    """Download transcript as .txt file."""
    path = get_transcript_path(request_id)
    
    if not path:
        raise HTTPException(
            status_code=404,
            detail=f"Transcript not found for request: {request_id}"
        )
    
    return FileResponse(
        path,
        media_type="text/plain",
        filename=f"transcript_{request_id}.txt"
    )


@app.get("/transcript/{request_id}")
def get_transcript(request_id: str):
    """Get transcript content as JSON."""
    text = read_transcript(request_id)
    
    if text is None:
        raise HTTPException(
            status_code=404,
            detail=f"Transcript not found for request: {request_id}"
        )
    
    return {
        "request_id": request_id,
        "text": text
    }


@app.get("/transcripts")
def get_all_transcripts():
    """List all available transcripts."""
    return {"transcripts": list_transcripts()}


# ============ STARTUP ============

@app.on_event("startup")
async def startup():
    """Pre-load default model on startup (optional)."""
    print("=" * 50)
    print("Speech-to-Text API Starting...")
    print(f"Device: {get_device()}")
    print(f"Available models: {list(WHISPER_MODELS.keys())}")
    print("=" * 50)
    
    # Optionally pre-load default model
    # load_model(DEFAULT_MODEL)


# ============ RUN SERVER ============

if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host=HOST,
        port=PORT,
        reload=True
    )
