import { useState, useEffect } from "react";

import Navbar from "./components/Navbar";
import ScanForm from "./components/ScanForm";
import Dashboard from "./components/Dashboard";
import ScanHistory from "./components/ScanHistory";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

function App() {

    const [results, setResults] = useState(null);

    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const [scans, setScans] = useState([]);
    const [historyLoading, setHistoryLoading] = useState(true);
    const [historyError, setHistoryError] = useState("");

    // Load scan history
    async function fetchHistory() {

        setHistoryLoading(true);
        setHistoryError("");

        try {

            const response = await fetch(
                `${API_URL}/api/scans`
            );

            if (!response.ok) {
                throw new Error("Unable to load scan history.");
            }

            const data = await response.json();

            setScans(data);

        } catch (error) {

            setHistoryError(error.message);

        } finally {

            setHistoryLoading(false);

        }
    }

    // Load history when application starts
    useEffect(() => {
        fetchHistory();
    }, []);

    // Start a new website scan
    async function handleScan(url) {

        setLoading(true);
        setResults(null);
        setError("");

        try {

            const response = await fetch(
                `${API_URL}/api/scan`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        url: url
                    })
                }
            );

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.detail || "Unable to scan website."
                );
            }

            setResults(data);

            // Refresh history after successful scan
            await fetchHistory();

        } catch (error) {

            setError(error.message);

        } finally {

            setLoading(false);

        }
    }

    // Retrieve an older scan
    async function handleSelectScan(scanId) {

        setError("");

        try {

            const response = await fetch(
                `${API_URL}/api/scans/${scanId}`
            );

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.detail || "Unable to retrieve scan."
                );
            }

            // Convert database response into Dashboard format
            const findings = data.findings || [];

            const formattedResults = {

                target: data.target_url,

                score: data.security_score,

                total: data.total_findings,

                critical: findings.filter(
                    item => item.severity?.toLowerCase() === "critical"
                ).length,

                high: findings.filter(
                    item => item.severity?.toLowerCase() === "high"
                ).length,

                medium: findings.filter(
                    item => item.severity?.toLowerCase() === "medium"
                ).length,

                low: findings.filter(
                    item => item.severity?.toLowerCase() === "low"
                ).length,

                findings: findings,

                aiAnalysis: data.ai_analysis,

                scan_id: data.id

            };

            setResults(formattedResults);

            // Scroll to report
            document.getElementById("results")?.scrollIntoView({
                behavior: "smooth"
            });

        } catch (error) {

            setError(error.message);

        }
    }

    return (

        <div>

            <Navbar />

            <main>

                <section className="hero" id="home">

                    <span className="tag">
                        AI POWERED WEBSITE SECURITY
                    </span>

                    <h1>
                        Discover Website
                        <span> Vulnerabilities</span>
                    </h1>

                    <p>
                        Analyse website security configurations,
                        identify potential weaknesses and receive
                        AI-assisted recommendations.
                    </p>

                    <div id="scanner">

                        <ScanForm
                            onScan={handleScan}
                            loading={loading}
                        />

                    </div>

                    {loading && (

                        <div className="loading">

                            <div className="spinner"></div>

                            <p>
                                Scanning website and generating report...
                            </p>

                        </div>

                    )}

                    {error && (

                        <div className="error-message">
                            <p>{error}</p>
                        </div>

                    )}

                </section>

                <Dashboard results={results} />

                <ScanHistory
                    scans={scans}
                    loading={historyLoading}
                    error={historyError}
                    onSelect={handleSelectScan}
                />

            </main>

            <footer>
                <p>
                    VulnScan AI | Educational Security Assessment Tool
                </p>
            </footer>

        </div>

    );
}

export default App;