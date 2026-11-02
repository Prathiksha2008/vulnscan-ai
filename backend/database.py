import sqlite3
import json
import os

from datetime import datetime, timezone


DATABASE_PATH = os.getenv(
    "DATABASE_PATH",
    os.path.join(os.path.dirname(__file__), "vulnscan.db")
)


def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            target_url TEXT NOT NULL,

            security_score INTEGER NOT NULL,

            total_findings INTEGER NOT NULL,

            findings TEXT NOT NULL,

            ai_analysis TEXT,

            scan_date TEXT NOT NULL

        )
    """)

    connection.commit()

    connection.close()


def save_scan(results):

    connection = get_connection()

    cursor = connection.cursor()

    scan_date = datetime.now(
        timezone.utc
    ).isoformat()

    cursor.execute("""

        INSERT INTO scans (

            target_url,
            security_score,
            total_findings,
            findings,
            ai_analysis,
            scan_date

        )

        VALUES (?, ?, ?, ?, ?, ?)

    """, (

        results["target"],
        results["score"],
        results["total"],
        json.dumps(results["findings"]),
        results["aiAnalysis"],
        scan_date

    ))

    scan_id = cursor.lastrowid

    connection.commit()

    connection.close()

    return scan_id


def get_all_scans():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        SELECT
            id,
            target_url,
            security_score,
            total_findings,
            scan_date

        FROM scans

        ORDER BY id DESC

    """)

    rows = cursor.fetchall()

    connection.close()

    return [dict(row) for row in rows]


def get_scan_by_id(scan_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        SELECT * FROM scans
        WHERE id = ?

    """, (scan_id,))

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    result = dict(row)

    result["findings"] = json.loads(
        result["findings"]
    )

    return result


initialize_database()