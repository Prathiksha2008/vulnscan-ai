function ScanHistory({ scans, loading, error, onSelect }) {

    if (loading) {
        return (
            <section className="scan-history">
                <h2>Recent Scans</h2>
                <p>Loading scan history...</p>
            </section>
        );
    }

    if (error) {
        return (
            <section className="scan-history">
                <h2>Recent Scans</h2>
                <p className="history-error">{error}</p>
            </section>
        );
    }

    return (
        <section className="scan-history" id="history">

            <div className="history-heading">
                <div>
                    <h2>Scan History</h2>
                    <p>Previously completed security scans</p>
                </div>

                <span>{scans.length} Records</span>
            </div>

            {scans.length === 0 ? (

                <div className="empty-state">
                    <p>No scan history available yet.</p>
                </div>

            ) : (

                <div className="history-list">

                    {scans.map((scan) => (

                        <div
                            className="history-item"
                            key={scan.id}
                            onClick={() => onSelect(scan.id)}
                            role="button"
                            tabIndex={0}
                            onKeyDown={(event) => {
                                if (event.key === "Enter") {
                                    onSelect(scan.id);
                                }
                            }}
                        >

                            <div className="history-info">

                                <h3>{scan.target_url}</h3>

                                <p>
                                    Scan ID: #{scan.id}
                                </p>

                                <small>
                                    {new Date(
                                        scan.scan_date
                                    ).toLocaleString()}
                                </small>

                            </div>

                            <div className="history-score">
                                <strong>
                                    {scan.security_score}/100
                                </strong>

                                <span>
                                    {scan.total_findings} Findings
                                </span>
                            </div>

                        </div>

                    ))}

                </div>

            )}

        </section>
    );
}

export default ScanHistory;