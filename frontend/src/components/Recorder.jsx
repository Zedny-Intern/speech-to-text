import { useState, useRef, useEffect } from 'react';

/**
 * Microphone Recorder Component
 * Record audio from the user's microphone
 */
function Recorder({ onRecordingComplete, disabled }) {
    const [isRecording, setIsRecording] = useState(false);
    const [recordingTime, setRecordingTime] = useState(0);
    const [hasPermission, setHasPermission] = useState(null);

    const mediaRecorderRef = useRef(null);
    const audioChunksRef = useRef([]);
    const timerRef = useRef(null);

    // Check microphone permission
    useEffect(() => {
        async function checkPermission() {
            try {
                const result = await navigator.permissions.query({ name: 'microphone' });
                setHasPermission(result.state === 'granted');

                result.onchange = () => {
                    setHasPermission(result.state === 'granted');
                };
            } catch {
                // Permissions API not supported, will check when recording starts
                setHasPermission(null);
            }
        }
        checkPermission();
    }, []);

    async function startRecording() {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({
                audio: {
                    channelCount: 1,
                    sampleRate: 16000,
                    echoCancellation: true,
                    noiseSuppression: true
                }
            });

            setHasPermission(true);
            audioChunksRef.current = [];

            const mediaRecorder = new MediaRecorder(stream, {
                mimeType: MediaRecorder.isTypeSupported('audio/webm')
                    ? 'audio/webm'
                    : 'audio/mp4'
            });

            mediaRecorder.ondataavailable = (event) => {
                if (event.data.size > 0) {
                    audioChunksRef.current.push(event.data);
                }
            };

            mediaRecorder.onstop = () => {
                const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' });
                onRecordingComplete(audioBlob);

                // Stop all tracks
                stream.getTracks().forEach(track => track.stop());
            };

            mediaRecorderRef.current = mediaRecorder;
            mediaRecorder.start(1000); // Collect data every second

            setIsRecording(true);
            setRecordingTime(0);

            // Start timer
            timerRef.current = setInterval(() => {
                setRecordingTime(t => t + 1);
            }, 1000);

        } catch (error) {
            console.error('Error starting recording:', error);
            setHasPermission(false);
        }
    }

    function stopRecording() {
        if (mediaRecorderRef.current && isRecording) {
            mediaRecorderRef.current.stop();
            setIsRecording(false);

            if (timerRef.current) {
                clearInterval(timerRef.current);
                timerRef.current = null;
            }
        }
    }

    function formatTime(seconds) {
        const mins = Math.floor(seconds / 60);
        const secs = seconds % 60;
        return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    }

    // Cleanup on unmount
    useEffect(() => {
        return () => {
            if (timerRef.current) {
                clearInterval(timerRef.current);
            }
        };
    }, []);

    return (
        <div className="card">
            <div className="card-title">
                <span>🎙️</span> Record Audio
            </div>

            <div className="recorder">
                <button
                    className={`record-button ${isRecording ? 'recording' : ''}`}
                    onClick={isRecording ? stopRecording : startRecording}
                    disabled={disabled}
                >
                    {isRecording ? '⏹️' : '🎤'}
                </button>

                <div className="record-status">
                    {isRecording ? 'Recording...' : 'Click to start recording'}
                </div>

                <div className="record-time">
                    {formatTime(recordingTime)}
                </div>

                {hasPermission === false && (
                    <div className="status status-error" style={{ marginTop: '1rem' }}>
                        <span>⚠️</span>
                        Microphone access denied. Please allow microphone access.
                    </div>
                )}
            </div>
        </div>
    );
}

export default Recorder;
