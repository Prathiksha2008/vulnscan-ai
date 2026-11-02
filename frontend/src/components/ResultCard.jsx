function ResultCard({ finding }) {

    return (

        <div className="result-card">

            <div className="result-top">

                <h3>{finding.name}</h3>

                <span className={`severity ${finding.severity.toLowerCase()}`}>
                    {finding.severity}
                </span>

            </div>

            <p>{finding.description}</p>

            <div className="recommendation">

                <strong>Recommendation:</strong>

                <p>{finding.recommendation}</p>

            </div>

        </div>

    );

}

export default ResultCard;