import requests
import socket
import ipaddress

from urllib.parse import urlparse, urljoin

def validate_url(url):

    parsed = urlparse(url)

    if parsed.scheme not in ["http", "https"]:
        raise ValueError("Only HTTP and HTTPS URLs are allowed.")

    if not parsed.hostname:
        raise ValueError("Invalid website URL.")

    if parsed.username or parsed.password:
        raise ValueError("URLs containing credentials are not allowed.")

    if parsed.path not in ["", "/"] or parsed.query or parsed.fragment:
        raise ValueError("Please enter only the website's main URL.")

    if parsed.port not in [None, 80, 443]:
        raise ValueError("Only standard HTTP and HTTPS ports are allowed.")

    hostname = parsed.hostname

    try:
        addresses = socket.getaddrinfo(
            hostname,
            None,
            type=socket.SOCK_STREAM
        )
    except socket.gaierror:
        raise ValueError("Could not resolve the website domain.")

    for address in addresses:

        ip = ipaddress.ip_address(address[4][0])

        if not ip.is_global:
            raise ValueError("Private or non-public IP addresses are not allowed.")

    return f"{parsed.scheme}://{hostname}"


def safe_request(url):

    current_url = validate_url(url)

    original_hostname = urlparse(current_url).hostname

    for _ in range(5):

        response = requests.get(
            current_url,
            timeout=5,
            allow_redirects=False,
            headers={
                "User-Agent": "VulnScanAI-Educational-Scanner"
            }
        )

        if response.status_code not in [301, 302, 303, 307, 308]:
            return response

        location = response.headers.get("Location")

        if not location:
            return response

        next_url = urljoin(current_url, location)
        next_url = validate_url(next_url)

        next_hostname = urlparse(next_url).hostname

        # Do not follow redirects to another domain
        if next_hostname != original_hostname:
            return response

        current_url = next_url

        response.close()

    raise ValueError("Too many redirects.")




def scan_website(url):

    url = validate_url(url)

    findings = []

    try:

        response = safe_request(url)

    except requests.exceptions.SSLError:

        findings.append({
            "name": "TLS Certificate Validation Failed",
            "severity": "High",
            "description": "The website's TLS certificate could not be verified.",
            "recommendation": "Check the certificate validity, hostname, certificate chain and expiry."
        })

        return create_report(url, findings)

    except requests.exceptions.RequestException:

        raise ValueError("Unable to connect to the target website.")

    headers = response.headers

    final_url = response.url

    is_https = final_url.startswith("https://")

    # 1. HTTPS check
    if not is_https:

        findings.append({
            "name": "HTTPS Not Enabled",
            "severity": "High",
            "description": "The final website connection is not using HTTPS.",
            "recommendation": "Configure HTTPS using a valid TLS certificate."
        })

    # 2. Content Security Policy
    if "Content-Security-Policy" not in headers:

        findings.append({
            "name": "Missing Content Security Policy",
            "severity": "Medium",
            "description": "The CSP response header was not detected.",
            "recommendation": "Configure an appropriate Content-Security-Policy header."
        })

    # 3. HSTS
    if is_https and "Strict-Transport-Security" not in headers:

        findings.append({
            "name": "Missing HSTS Header",
            "severity": "Medium",
            "description": "The Strict-Transport-Security header was not detected.",
            "recommendation": "Configure HSTS with an appropriate max-age value."
        })

    # 4. X-Content-Type-Options
    if headers.get("X-Content-Type-Options", "").lower() != "nosniff":

        findings.append({
            "name": "Missing X-Content-Type-Options",
            "severity": "Low",
            "description": "The nosniff directive was not detected.",
            "recommendation": "Configure X-Content-Type-Options: nosniff."
        })

    # 5. Server information exposure
    if "Server" in headers:

        findings.append({
            "name": "Server Information Exposure",
            "severity": "Low",
            "description": "The response exposes a Server header.",
            "recommendation": "Review whether server identification information needs to be disclosed."
        })

    # 6. Cookie security
    cookie_headers = response.raw.headers.getlist("Set-Cookie")

    for cookie in cookie_headers:

        cookie_attributes = [
            item.strip().lower()
            for item in cookie.split(";")[1:]
        ]

        if is_https and "secure" not in cookie_attributes:

            findings.append({
                "name": "Cookie Missing Secure Attribute",
                "severity": "Medium",
                "description": "A cookie was returned without the Secure attribute.",
                "recommendation": "Set the Secure attribute on cookies that should only be transmitted over HTTPS."
            })

        if "httponly" not in cookie_attributes:

            findings.append({
                "name": "Cookie Missing HttpOnly Attribute",
                "severity": "Medium",
                "description": "A cookie was returned without the HttpOnly attribute.",
                "recommendation": "Use HttpOnly for cookies that should not be accessible to client-side JavaScript."
            })

        if not any(
            attribute.startswith("samesite=")
            for attribute in cookie_attributes
        ):

            findings.append({
                "name": "Cookie Missing SameSite Attribute",
                "severity": "Low",
                "description": "A cookie was returned without an explicit SameSite attribute.",
                "recommendation": "Configure an appropriate SameSite policy."
            })

    response.close()

    # 7. HTTP to HTTPS redirection
    hostname = urlparse(url).hostname

    try:

        http_response = safe_request(
            f"http://{hostname}"
        )

        if not http_response.url.startswith("https://"):

            findings.append({
                "name": "HTTP to HTTPS Redirect Missing",
                "severity": "Medium",
                "description": "HTTP requests did not end at an HTTPS URL.",
                "recommendation": "Configure HTTP requests to redirect to HTTPS."
            })

        http_response.close()

    except requests.exceptions.RequestException:

        pass

    return create_report(url, findings)


def create_report(url, findings):

    critical = sum(
        1 for item in findings
        if item["severity"] == "Critical"
    )

    high = sum(
        1 for item in findings
        if item["severity"] == "High"
    )

    medium = sum(
        1 for item in findings
        if item["severity"] == "Medium"
    )

    low = sum(
        1 for item in findings
        if item["severity"] == "Low"
    )

    deductions = (
        critical * 30 +
        high * 20 +
        medium * 10 +
        low * 5
    )

    score = max(0, 100 - deductions)

    return {
        "target": url,
        "score": score,
        "total": len(findings),
        "critical": critical,
        "high": high,
        "medium": medium,
        "low": low,
        "findings": findings,
        "aiAnalysis": (
            "AI analysis will be integrated in Phase 5. "
            "The findings above are generated by deterministic security checks."
        )
    }