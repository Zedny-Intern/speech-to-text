# Multilingual Speech-to-Text Application

A web-based Speech-to-Text (ASR) system supporting Arabic, English, and code-switching using Faster Whisper.

## Features

- 🎙️ **Upload or Record** - Support for audio/video file upload and live microphone recording
- 🤖 **Multiple Models** - Choose from Whisper models (Tiny → Large-v3)
- 🌍 **Multilingual** - Arabic, English, and mixed-language support
- ⚡ **GPU Accelerated** - Automatic GPU detection for faster processing
- 📥 **Download** - Save transcripts as .txt files
- 🎨 **Modern UI** - Beautiful dark theme with smooth animations

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js 18+
- FFmpeg (for audio processing)

### Install FFmpeg

**Windows (with Chocolatey):**
```bash
choco install ffmpeg
```

**Or download from:** https://ffmpeg.org/download.html

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run server
python app.py
```

Backend runs at: http://localhost:8000

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend runs at: http://localhost:5173

## Usage

1. **Select a Model** - Choose based on your hardware and accuracy needs
2. **Upload or Record** - Drag & drop audio/video files or record with microphone
3. **Transcribe** - Click the Transcribe button
4. **Download** - Save your transcript as a .txt file

## Whisper Models

| Model | Size | VRAM | Speed | Best For |
|-------|------|------|-------|----------|
| Tiny | 75MB | 1GB | ⚡⚡⚡⚡⚡ | Quick drafts |
| Base | 142MB | 1GB | ⚡⚡⚡⚡ | Basic quality |
| Small | 466MB | 2GB | ⚡⚡⚡ | Balanced |
| Medium | 1.5GB | 4GB | ⚡⚡ | Recommended |
| Large-v2 | 3GB | 6GB | ⚡ | High accuracy |
| Large-v3 | 3GB | 6GB | ⚡ | Best accuracy |

## Supported Formats

**Audio:** MP3, WAV, M4A, OGG, FLAC  
**Video:** MP4, AVI, MKV, MOV, WebM

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/status` | GET | Health check |
| `/models` | GET | List available models |
| `/transcribe` | POST | Upload and transcribe file |
| `/download/{id}` | GET | Download transcript |

## Project Structure

```
STT/
├── backend/
│   ├── app.py              # FastAPI server
│   ├── config.py           # Settings
│   ├── requirements.txt    # Python dependencies
│   ├── utils/
│   │   ├── audio_processing.py
│   │   ├── chunker.py
│   │   ├── file_manager.py
│   │   └── model_loader.py
│   └── services/
│       └── transcriber.py
│
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   ├── index.css
    │   ├── api/
    │   └── components/
    └── package.json
```

## License

MIT License
