import { useState } from "react";

function ScanForm({ onScan, loading }) {

    const [url, setUrl] = useState("");

    function handleSubmit(event) {

        event.preventDefault();

        if (!url.trim()) {
            alert("Please enter a website URL");
            return;
        }

        let formattedUrl = url.trim();

        if (!/^https?:\/\//i.test(formattedUrl)) {
            formattedUrl = "https://" + formattedUrl;
        }

        try {

            const parsedUrl = new URL(formattedUrl);

            if (
                !["http:", "https:"].includes(parsedUrl.protocol) ||
                !parsedUrl.hostname.includes(".")
            ) {
                throw new Error("Invalid URL");
            }

            onScan(formattedUrl);

        } catch {

            alert("Please enter a valid website URL");

        }
    }

    return (

        <form className="scan-form" onSubmit={handleSubmit}>

            <input
                type="text"
                placeholder="Enter website URL (example.com)"
                value={url}
                onChange={(event) => setUrl(event.target.value)}
            />

            <button type="submit" disabled={loading}>

                {loading ? "Scanning..." : "Start Scan →"}

            </button>

        </form>

    );
}

export default ScanForm;