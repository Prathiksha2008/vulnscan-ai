function Navbar() {
    return (
        <nav className="navbar">

            <div className="logo">
                <span>🛡️</span>
                VulnScan AI
            </div>

            <div className="nav-links">
                <a href="#home">Home</a>
                <a href="#scanner">Scanner</a>
                <a href="#results">Results</a>
            </div>

            <button className="nav-button">
                Security Scanner
            </button>

        </nav>
    );
}

export default Navbar;