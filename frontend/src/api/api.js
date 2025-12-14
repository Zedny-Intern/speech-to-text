/**
 * API client for Speech-to-Text backend
 */

const API_BASE = 'http://localhost:8000';

// Get available models
export async function getModels() {
    const response = await fetch(`${API_BASE}/models`);
    if (!response.ok) throw new Error('Failed to fetch models');
    return response.json();
}

// Get API status
export async function getStatus() {
    const response = await fetch(`${API_BASE}/status`);
    if (!response.ok) throw new Error('API not available');
    return response.json();
}

// Transcribe file
export async function transcribeFile(file, model = 'small') {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('model', model);

    const response = await fetch(`${API_BASE}/transcribe`, {
        method: 'POST',
        body: formData,
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'Transcription failed');
    }

    return response.json();
}

// Transcribe recorded audio
export async function transcribeRecorded(audioBlob, model = 'small') {
    const formData = new FormData();
    formData.append('audio_data', audioBlob, 'recording.wav');
    formData.append('model', model);

    const response = await fetch(`${API_BASE}/transcribe-recorded`, {
        method: 'POST',
        body: formData,
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'Transcription failed');
    }

    return response.json();
}

// Download transcript
export function getDownloadUrl(requestId) {
    return `${API_BASE}/download/${requestId}`;
}

// Get transcript text
export async function getTranscript(requestId) {
    const response = await fetch(`${API_BASE}/transcript/${requestId}`);
    if (!response.ok) throw new Error('Transcript not found');
    return response.json();
}
