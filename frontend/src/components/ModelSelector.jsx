/**
 * Model Selector Component
 * Select which Whisper model to use for transcription
 */
function ModelSelector({ selectedModel, onModelSelect, disabled }) {
    const models = [
        {
            id: 'tiny',
            name: 'Tiny',
            size: '75 MB',
            speed: '⚡⚡⚡⚡⚡',
            quality: 'Basic',
            description: 'Fastest, lowest quality'
        },
        {
            id: 'base',
            name: 'Base',
            size: '142 MB',
            speed: '⚡⚡⚡⚡',
            quality: 'Good',
            description: 'Fast with decent quality'
        },
        {
            id: 'small',
            name: 'Small',
            size: '466 MB',
            speed: '⚡⚡⚡',
            quality: 'Better',
            description: 'Balanced speed & quality'
        },
        {
            id: 'medium',
            name: 'Medium',
            size: '1.5 GB',
            speed: '⚡⚡',
            quality: 'High',
            description: 'Recommended for most uses'
        },
        {
            id: 'large-v2',
            name: 'Large V2',
            size: '3 GB',
            speed: '⚡',
            quality: 'Excellent',
            description: 'High accuracy, slower'
        },
        {
            id: 'large-v3',
            name: 'Large V3',
            size: '3 GB',
            speed: '⚡',
            quality: 'Best',
            description: 'Latest & most accurate'
        }
    ];

    return (
        <div className="card model-selector">
            <div className="card-title">
                <span>🤖</span> Select Model
            </div>

            <p style={{ color: 'var(--text-secondary)', marginBottom: '1rem', fontSize: '0.9rem' }}>
                Choose a Whisper model. Larger models are more accurate but slower.
            </p>

            <div className="model-grid">
                {models.map(model => (
                    <div
                        key={model.id}
                        className={`model-card ${selectedModel === model.id ? 'selected' : ''}`}
                        onClick={() => !disabled && onModelSelect(model.id)}
                        style={{ opacity: disabled ? 0.6 : 1, cursor: disabled ? 'not-allowed' : 'pointer' }}
                    >
                        <div className="model-name">{model.name}</div>
                        <div className="model-size">{model.size}</div>
                        <div className="model-speed">{model.speed}</div>
                    </div>
                ))}
            </div>
        </div>
    );
}

export default ModelSelector;
