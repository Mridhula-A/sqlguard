
import json
import sqlite3
from pathlib import Path


def get_connection(database_path):
    Path(database_path).parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database(database_path):
    with get_connection(database_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target_url TEXT NOT NULL,
                scan_status TEXT NOT NULL DEFAULT 'queued',
                findings_count INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Add result_json to older databases without deleting existing records.
        columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(scans)"
            ).fetchall()
        }

        if "result_json" not in columns:
            connection.execute(
                "ALTER TABLE scans ADD COLUMN result_json TEXT"
            )

        connection.commit()


def save_scan(database_path, target_url, result):
    findings_count = int(result.get("total_findings", 0))

    with get_connection(database_path) as connection:
        cursor = connection.execute("""
            INSERT INTO scans (
                target_url,
                scan_status,
                findings_count,
                result_json
            )
            VALUES (?, ?, ?, ?)
        """, (
            target_url,
            "completed",
            findings_count,
            json.dumps(result)
        ))

        connection.commit()
        return cursor.lastrowid


def get_scans(database_path, limit=20):
    limit = max(1, min(int(limit), 100))

    with get_connection(database_path) as connection:
        rows = connection.execute("""
            SELECT id, target_url, scan_status,
                   findings_count, created_at
            FROM scans
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

        return [dict(row) for row in rows]


def get_scan_by_id(database_path, scan_id):
    with get_connection(database_path) as connection:
        row = connection.execute("""
            SELECT *
            FROM scans
            WHERE id = ?
        """, (scan_id,)).fetchone()

        if row is None:
            return None

        record = dict(row)

        try:
            record["result"] = json.loads(
                record.get("result_json") or "{}"
            )
        except (TypeError, json.JSONDecodeError):
            record["result"] = {}

        return record
