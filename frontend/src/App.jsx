import { useState } from 'react';
import FileUploader from './components/FileUploader';
import Recorder from './components/Recorder';
import ModelSelector from './components/ModelSelector';
import TranscriptView from './components/TranscriptView';
import DownloadButton from './components/DownloadButton';
import { transcribeFile, transcribeRecorded } from './api/api';

/**
 * Main App Component
 * Speech-to-Text Application
 */
function App() {
    // State
    const [selectedFile, setSelectedFile] = useState(null);
    const [recordedAudio, setRecordedAudio] = useState(null);
    const [selectedModel, setSelectedModel] = useState('small');
    const [transcript, setTranscript] = useState('');
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState(null);
    const [requestId, setRequestId] = useState(null);
    const [detectedLanguage, setDetectedLanguage] = useState(null);

    // Handle file selection
    function handleFileSelect(file) {
        setSelectedFile(file);
        setRecordedAudio(null);
        setError(null);
    }

    // Handle recording complete
    function handleRecordingComplete(audioBlob) {
        setRecordedAudio(audioBlob);
        setSelectedFile(null);
        setError(null);
    }

    // Handle model selection
    function handleModelSelect(model) {
        setSelectedModel(model);
    }

    // Transcribe
    async function handleTranscribe() {
        if (!selectedFile && !recordedAudio) {
            setError('Please upload a file or record audio first');
            return;
        }

        setIsLoading(true);
        setError(null);
        setTranscript('');
        setRequestId(null);
        setDetectedLanguage(null);

        try {
            let result;

            if (selectedFile) {
                result = await transcribeFile(selectedFile, selectedModel);
            } else if (recordedAudio) {
                result = await transcribeRecorded(recordedAudio, selectedModel);
            }

            setTranscript(result.text);
            setRequestId(result.request_id);
            setDetectedLanguage(result.language);

        } catch (err) {
            setError(err.message || 'Transcription failed');
        } finally {
            setIsLoading(false);
        }
    }

    // Clear all
    function handleClear() {
        setSelectedFile(null);
        setRecordedAudio(null);
        setTranscript('');
        setError(null);
        setRequestId(null);
        setDetectedLanguage(null);
    }

    const hasInput = selectedFile || recordedAudio;
    const canTranscribe = hasInput && !isLoading;

    return (
        <div className="app">
            {/* Header */}
            <header className="header">
                <div className="header-icon">🎙️</div>
                <h1>Speech to Text</h1>
                <p>Multilingual AI transcription powered by Whisper</p>
            </header>

            {/* Model Selector */}
            <ModelSelector
                selectedModel={selectedModel}
                onModelSelect={handleModelSelect}
                disabled={isLoading}
            />

            {/* Main Content */}
            <div className="main-content">
                {/* File Upload */}
                <FileUploader
                    onFileSelect={handleFileSelect}
                    disabled={isLoading}
                />

                {/* Recorder */}
                <Recorder
                    onRecordingComplete={handleRecordingComplete}
                    disabled={isLoading}
                />
            </div>

            {/* Action Buttons */}
            <div style={{
                display: 'flex',
                gap: '1rem',
                justifyContent: 'center',
                marginBottom: '2rem',
                flexWrap: 'wrap'
            }}>
                <button
                    className="btn btn-primary"
                    onClick={handleTranscribe}
                    disabled={!canTranscribe}
                    style={{ minWidth: '200px' }}
                >
                    {isLoading ? '⏳ Processing...' : '✨ Transcribe'}
                </button>

                {hasInput && (
                    <button
                        className="btn btn-secondary"
                        onClick={handleClear}
                        disabled={isLoading}
                    >
                        🗑️ Clear
                    </button>
                )}

                {requestId && (
                    <DownloadButton
                        requestId={requestId}
                        disabled={isLoading}
                    />
                )}
            </div>

            {/* Transcript View */}
            <TranscriptView
                transcript={transcript}
                isLoading={isLoading}
                error={error}
                language={detectedLanguage}
                model={selectedModel}
            />

            {/* Footer */}
            <footer className="footer">
                <p>
                    Supports Arabic, English, and code-switching •
                    Powered by <a href="https://github.com/openai/whisper" target="_blank" rel="noopener">Faster Whisper</a>
                </p>
            </footer>
        </div>
    );
}

export default App;
