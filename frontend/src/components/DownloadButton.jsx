/**
 * Download Button Component
 * Download transcript as .txt file
 */
import { getDownloadUrl } from '../api/api';

function DownloadButton({ requestId, disabled }) {

    function handleDownload() {
        if (requestId) {
            const url = getDownloadUrl(requestId);
            window.open(url, '_blank');
        }
    }

    return (
        <button
            className="btn btn-success"
            onClick={handleDownload}
            disabled={disabled || !requestId}
        >
            ⬇️ Download Transcript
        </button>
    );
}

export default DownloadButton;
