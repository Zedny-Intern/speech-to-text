# ASR Technical Documentation

## Overview

This document provides technical details about the Speech-to-Text system using Faster Whisper.

## Whisper Models Comparison

### Model Specifications

| Model | Parameters | Disk Size | Memory | Languages |
|-------|------------|-----------|--------|-----------|
| tiny | 39M | 75 MB | ~1 GB | 99 |
| base | 74M | 142 MB | ~1 GB | 99 |
| small | 244M | 466 MB | ~2 GB | 99 |
| medium | 769M | 1.5 GB | ~4 GB | 99 |
| large-v2 | 1550M | 3 GB | ~6 GB | 99 |
| large-v3 | 1550M | 3 GB | ~6 GB | 99 |

### Hardware Recommendations

| GPU | Recommended Model | Real-Time? |
|-----|------------------|------------|
| CPU Only | tiny, base | No |
| GTX 1050 / MX450 | small | Maybe |
| RTX 2060–3060 | medium | Yes |
| RTX 3070–4070 | large-v2 | Yes |
| RTX 4090 | large-v3 | Yes |

## Code-Switching Support

Whisper automatically handles:
- Arabic → English transitions
- English → Arabic transitions
- Mixed-language sentences
- Arabic dialects (Egyptian, Gulf, etc.)

### Language Detection

The model automatically detects the primary language and handles switches. No need to specify language explicitly.

## Audio Processing Pipeline

1. **Input Validation**
   - Check supported formats (MP3, WAV, MP4, etc.)
   - Validate file size

2. **Conversion**
   - Extract audio from video (ffmpeg)
   - Convert to WAV format
   - Resample to 16kHz mono

3. **Chunking**
   - Split long audio into 30-second chunks
   - Add 0.5-second overlap
   - Preserve timestamps

4. **Transcription**
   - Load Whisper model
   - Process each chunk
   - Merge results with adjusted timestamps

5. **Output**
   - Save as .txt file
   - Return JSON with text and segments

## API Reference

### GET /status
Check API health.

**Response:**
```json
{
  "status": "healthy",
  "device": "cuda",
  "models_available": ["tiny", "base", "small", "medium", "large-v2", "large-v3"]
}
```

### GET /models
List available models with details.

**Response:**
```json
{
  "device": "cuda",
  "models": {...},
  "loaded_models": ["small"],
  "default_model": "small"
}
```

### POST /transcribe
Upload and transcribe a file.

**Request:**
- `file`: Audio/video file (multipart)
- `model`: Model name (form field, default: "small")

**Response:**
```json
{
  "success": true,
  "request_id": "20231214_123456_abc123",
  "model": "small",
  "text": "Transcribed text...",
  "segments": [...],
  "language": "ar"
}
```

### GET /download/{request_id}
Download transcript as .txt file.

## Performance Optimization

### GPU Acceleration
- Uses CUDA for NVIDIA GPUs
- Falls back to CPU if no GPU available
- Uses float16 on GPU, int8 on CPU

### Model Caching
- Models loaded once and cached in memory
- Reduces subsequent transcription latency
- Can unload models to free memory

### Chunking Strategy
- 30-second chunks prevent memory overflow
- 0.5-second overlap ensures smooth transitions
- Parallel processing possible for multi-GPU setups

## Troubleshooting

### Common Issues

**"CUDA out of memory"**
- Use smaller model
- Reduce batch size
- Close other GPU applications

**"FFmpeg not found"**
- Install FFmpeg: `choco install ffmpeg`
- Add to PATH

**Slow transcription**
- Use GPU if available
- Try smaller model
- Check audio length

**Poor Arabic accuracy**
- Use medium or larger model
- Ensure clear audio quality
- Check for background noise
