"""
Whisper model loader utilities.
Load and cache Faster Whisper models.
"""

import torch
from faster_whisper import WhisperModel

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from config import WHISPER_MODELS, DEFAULT_MODEL

# Global model cache
_model_cache = {}


def get_device():
    """Detect available device (GPU or CPU)."""
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def get_compute_type():
    """Get optimal compute type based on device."""
    device = get_device()
    if device == "cuda":
        # Use float16 for GPU
        return "float16"
    else:
        # Use int8 for CPU (faster)
        return "int8"


def load_model(model_name=None):
    """
    Load a Whisper model.
    Uses caching to avoid reloading the same model.
    
    Args:
        model_name: Name of model (tiny, base, small, medium, large-v2, large-v3)
    
    Returns:
        WhisperModel instance
    """
    if model_name is None:
        model_name = DEFAULT_MODEL
    
    # Validate model name
    if model_name not in WHISPER_MODELS:
        raise ValueError(f"Unknown model: {model_name}. Available: {list(WHISPER_MODELS.keys())}")
    
    # Check cache
    if model_name in _model_cache:
        print(f"Using cached model: {model_name}")
        return _model_cache[model_name]
    
    # Load model
    device = get_device()
    compute_type = get_compute_type()
    
    print(f"Loading model: {model_name} on {device} with {compute_type}")
    
    model = WhisperModel(
        model_name,
        device=device,
        compute_type=compute_type
    )
    
    # Cache the model
    _model_cache[model_name] = model
    
    print(f"Model {model_name} loaded successfully!")
    return model


def unload_model(model_name):
    """Unload a model from cache to free memory."""
    if model_name in _model_cache:
        del _model_cache[model_name]
        # Force garbage collection
        import gc
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        print(f"Model {model_name} unloaded")


def unload_all_models():
    """Unload all cached models."""
    global _model_cache
    _model_cache = {}
    import gc
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    print("All models unloaded")


def get_loaded_models():
    """Get list of currently loaded models."""
    return list(_model_cache.keys())


def get_model_info():
    """Get information about available models."""
    device = get_device()
    return {
        "device": device,
        "models": WHISPER_MODELS,
        "loaded_models": get_loaded_models(),
        "default_model": DEFAULT_MODEL
    }
