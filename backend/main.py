from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl

from scanner import scan_website
from database import save_scan, get_all_scans, get_scan_by_id
from ai_analyzer import analyze_findings


app = FastAPI(
    title="VulnScan AI",
    description="AI-Based Website Vulnerability Scanner",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173","http://127.0.0.1:5173","https://vulnscan-ai-nine.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ScanRequest(BaseModel):

    url: HttpUrl


@app.get("/")
def home():

    return {
        "message": "VulnScan AI Backend is running!"
    }


@app.post("/api/scan")
def start_scan(request: ScanRequest):

    try:

        print("STEP 1: Starting website scan")

        results = scan_website(str(request.url))

        print("STEP 2: Website scan completed")

        results["aiAnalysis"] = analyze_findings(
            results["target"],
            results["score"],
            results["findings"]
        )

        print("STEP 3: Gemini analysis completed")

        scan_id = save_scan(results)

        print("STEP 4: Database save completed")

        results["scan_id"] = scan_id

        return results

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        print("Scanning error:", error)

        raise HTTPException(
            status_code=500,
            detail="An unexpected scanning error occurred."
        )


@app.get("/api/scans")
def scan_history():

    return get_all_scans()


@app.get("/api/scans/{scan_id}")
def scan_details(scan_id: int):

    result = get_scan_by_id(scan_id)

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Scan not found."
        )

    return result