import { useState, useRef } from 'react';

/**
 * File Upload Component
 * Drag & drop or click to upload audio/video files
 */
function FileUploader({ onFileSelect, disabled }) {
    const [dragOver, setDragOver] = useState(false);
    const [selectedFile, setSelectedFile] = useState(null);
    const inputRef = useRef(null);

    const supportedFormats = '.mp3,.wav,.m4a,.ogg,.flac,.mp4,.avi,.mkv,.mov,.webm';

    function handleDragOver(e) {
        e.preventDefault();
        setDragOver(true);
    }

    function handleDragLeave(e) {
        e.preventDefault();
        setDragOver(false);
    }

    function handleDrop(e) {
        e.preventDefault();
        setDragOver(false);

        const file = e.dataTransfer.files[0];
        if (file) {
            selectFile(file);
        }
    }

    function handleClick() {
        inputRef.current?.click();
    }

    function handleChange(e) {
        const file = e.target.files[0];
        if (file) {
            selectFile(file);
        }
    }

    function selectFile(file) {
        setSelectedFile(file);
        onFileSelect(file);
    }

    function formatFileSize(bytes) {
        if (bytes < 1024) return bytes + ' B';
        if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
        return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
    }

    function clearFile() {
        setSelectedFile(null);
        onFileSelect(null);
        if (inputRef.current) {
            inputRef.current.value = '';
        }
    }

    return (
        <div className="card">
            <div className="card-title">
                <span>📁</span> Upload File
            </div>

            <div
                className={`upload-zone ${dragOver ? 'dragover' : ''}`}
                onDragOver={handleDragOver}
                onDragLeave={handleDragLeave}
                onDrop={handleDrop}
                onClick={handleClick}
            >
                <span className="upload-icon">🎵</span>
                <div className="upload-text">
                    Drop audio/video file here or click to browse
                </div>
                <div className="upload-hint">
                    Supports: MP3, WAV, MP4, M4A, OGG, FLAC, AVI, MKV
                </div>

                <input
                    ref={inputRef}
                    type="file"
                    className="file-input"
                    accept={supportedFormats}
                    onChange={handleChange}
                    disabled={disabled}
                />
            </div>

            {selectedFile && (
                <div className="file-selected fade-in">
                    <div>
                        <span className="file-name">📄 {selectedFile.name}</span>
                        <span style={{ color: 'var(--text-muted)', marginLeft: '0.5rem' }}>
                            ({formatFileSize(selectedFile.size)})
                        </span>
                    </div>
                    <button
                        onClick={(e) => { e.stopPropagation(); clearFile(); }}
                        style={{
                            background: 'none',
                            border: 'none',
                            color: 'var(--text-muted)',
                            cursor: 'pointer',
                            fontSize: '1.2rem'
                        }}
                    >
                        ✕
                    </button>
                </div>
            )}
        </div>
    );
}

export default FileUploader;
