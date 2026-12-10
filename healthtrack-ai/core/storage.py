"""SQLite persistence for saved results (parameterised queries only)."""
import json
import sqlite3
from contextlib import closing
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from .config import DB_PATH
from .service import AnalysisResult

_SCHEMA = """
CREATE TABLE IF NOT EXISTS saved_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT NOT NULL,
    symptoms TEXT NOT NULL,
    predictions TEXT NOT NULL,
    name TEXT,
    age INTEGER,
    gender TEXT
)
"""
# Columns added after the first version; added to older databases automatically.
_LATER_COLUMNS = {"name": "TEXT", "age": "INTEGER", "gender": "TEXT"}


@dataclass(frozen=True)
class SavedResult:
    id: int
    created_at: str
    symptoms: list[str]
    predictions: list[dict]
    name: str | None
    age: int | None
    gender: str | None


def _connect(db_path: Path) -> sqlite3.Connection:
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute(_SCHEMA)
    existing = {row[1] for row in conn.execute("PRAGMA table_info(saved_results)")}
    for column, ddl in _LATER_COLUMNS.items():  # constants, not user input
        if column not in existing:
            conn.execute(f"ALTER TABLE saved_results ADD COLUMN {column} {ddl}")
    conn.commit()
    return conn


def save_result(result: AnalysisResult, db_path: Path = DB_PATH) -> int:
    predictions = [
        {"condition": p.condition, "confidence": round(p.confidence, 6)}
        for p in result.predictions
    ]
    with closing(_connect(db_path)) as conn, conn:
        cursor = conn.execute(
            "INSERT INTO saved_results (created_at, symptoms, predictions, name, age, gender) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (
                datetime.now(timezone.utc).isoformat(timespec="seconds"),
                json.dumps(result.symptoms),
                json.dumps(predictions),
                result.profile.name,
                result.profile.age,
                result.profile.gender,
            ),
        )
        return cursor.lastrowid


def list_results(db_path: Path = DB_PATH, limit: int = 50) -> list[SavedResult]:
    with closing(_connect(db_path)) as conn:
        rows = conn.execute(
            "SELECT id, created_at, symptoms, predictions, name, age, gender "
            "FROM saved_results ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [
        SavedResult(r[0], r[1], json.loads(r[2]), json.loads(r[3]), r[4], r[5], r[6])
        for r in rows
    ]