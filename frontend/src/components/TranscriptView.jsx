/**
 * Transcript View Component
 * Display transcription results
 */
function TranscriptView({ transcript, isLoading, error, language, model }) {

    function copyToClipboard() {
        if (transcript) {
            navigator.clipboard.writeText(transcript);
        }
    }

    return (
        <div className="card transcript-card">
            <div className="card-title">
                <span>📝</span> Transcription
            </div>

            {isLoading ? (
                <div className="loading">
                    <div className="loading-spinner"></div>
                    <div className="loading-text">
                        Transcribing audio with {model || 'Whisper'}...
                    </div>
                    <p style={{ color: 'var(--text-muted)', fontSize: '0.85rem', marginTop: '0.5rem' }}>
                        This may take a moment for longer files
                    </p>
                </div>
            ) : error ? (
                <div className="status status-error">
                    <span>❌</span>
                    <span>{error}</span>
                </div>
            ) : transcript ? (
                <div className="fade-in">
                    <div className="transcript-content">
                        {transcript}
                    </div>

                    <div className="transcript-info">
                        {language && (
                            <div className="info-item">
                                <span>🌐</span>
                                <span>Language: {language}</span>
                            </div>
                        )}
                        {model && (
                            <div className="info-item">
                                <span>🤖</span>
                                <span>Model: {model}</span>
                            </div>
                        )}
                        <div className="info-item">
                            <span>📊</span>
                            <span>{transcript.length} characters</span>
                        </div>
                    </div>

                    <div className="transcript-actions">
                        <button className="btn btn-secondary" onClick={copyToClipboard}>
                            📋 Copy Text
                        </button>
                    </div>
                </div>
            ) : (
                <div className="transcript-placeholder">
                    <span>💬</span>
                    <p>Upload a file or record audio to see transcription here</p>
                </div>
            )}
        </div>
    );
}

export default TranscriptView;
