import ReactMarkdown from "react-markdown";
import ResultCard from "./ResultCard";


function Dashboard({ results }) {

    if (!results) {

        return null;

    }


    return (

        <section className="dashboard" id="results">

            <h2>Security Analysis Report</h2>


            <p className="target">
                Target: {results.target}
            </p>


            {results.scan_id && (

                <p>
                    Scan ID: #{results.scan_id}
                </p>

            )}


            <div className="score-card">

                <h3>Security Score</h3>

                <div className="score">
                    {results.score}/100
                </div>

                <p>
                    {results.score >= 80
                        ? "Good Security Configuration"
                        : results.score >= 50
                        ? "Needs Improvement"
                        : "Poor Security Configuration"}
                </p>

            </div>


            <div className="summary-grid">

                <div className="summary-box">
                    <h3>{results.total}</h3>
                    <p>Total Findings</p>
                </div>

                <div className="summary-box critical">
                    <h3>{results.critical}</h3>
                    <p>Critical</p>
                </div>

                <div className="summary-box high">
                    <h3>{results.high}</h3>
                    <p>High</p>
                </div>

                <div className="summary-box medium">
                    <h3>{results.medium}</h3>
                    <p>Medium</p>
                </div>

                <div className="summary-box low">
                    <h3>{results.low}</h3>
                    <p>Low</p>
                </div>

            </div>


            <h2>Detected Issues</h2>


            <div className="results-list">

                {results.findings.map((finding, index) => (

                    <ResultCard
                        key={index}
                        finding={finding}
                    />

                ))}

            </div>


            <div className="ai-analysis">
                <h3>🤖 AI Analysis</h3>

                <div className="ai-analysis-content">
    <ReactMarkdown>
        {results.aiAnalysis}
    </ReactMarkdown>
</div>
            </div>

        </section>

    );

}


export default Dashboard;