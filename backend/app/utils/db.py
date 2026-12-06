"""
Backend Data Utility: SQLite Connection & Initialization Manager
Enforces foreign keys, manages connection lifecycle, and bootstraps schema & seeds.
"""

import os
import sqlite3
from contextlib import contextmanager
from typing import Generator, Dict, Any
from werkzeug.security import generate_password_hash
from backend.config import DATABASE_PATH, SCHEMA_PATH, SEED_PATH, DATABASE_DIR, ADMIN_PASSWORD


def get_db_path() -> str:
    """Returns absolute path of the SQLite database file."""
    return DATABASE_PATH


@contextmanager
def get_db_connection() -> Generator[sqlite3.Connection, None, None]:
    """
    Context manager providing a managed SQLite connection.
    Enforces foreign keys, busy timeout, and WAL mode for concurrent access with DB Browser.
    """
    os.makedirs(DATABASE_DIR, exist_ok=True)
    conn = sqlite3.connect(DATABASE_PATH, timeout=10.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA busy_timeout = 5000;")
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn
        conn.commit()
        try:
            conn.execute("PRAGMA wal_checkpoint(PASSIVE);")
        except sqlite3.OperationalError:
            pass
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def initialize_database(force_reseed: bool = False) -> None:
    """
    Initializes database tables and seeds demo data if database does not exist.
    """
    os.makedirs(DATABASE_DIR, exist_ok=True)
    db_exists = os.path.exists(DATABASE_PATH)

    if not db_exists or force_reseed:
        conn = sqlite3.connect(DATABASE_PATH, timeout=20.0)
        try:
            conn.execute("PRAGMA foreign_keys = OFF;")
            if os.path.exists(SCHEMA_PATH):
                with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
                    conn.executescript(f.read())
            if os.path.exists(SEED_PATH):
                with open(SEED_PATH, "r", encoding="utf-8") as f:
                    conn.executescript(f.read())
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.commit()
        finally:
            conn.close()

    ensure_users_auth_schema()
    ensure_found_items_ownership_schema()


def ensure_found_items_ownership_schema() -> None:
    """
    Idempotently upgrades found_items table with a user_id foreign key column
    to associate found items with reporting users/faculty.
    Safely associates existing records without data loss.
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cols = {row["name"] for row in cursor.execute("PRAGMA table_info(found_items);").fetchall()}

        if "user_id" not in cols:
            cursor.execute("ALTER TABLE found_items ADD COLUMN user_id INTEGER REFERENCES users(user_id) ON DELETE SET NULL;")

        cursor.execute("CREATE INDEX IF NOT EXISTS idx_found_items_user ON found_items(user_id);")

        # Map initial demo found items to realistic creator accounts if not yet set
        # Rahul Verma (user_id=1, student): reported item 1 (Scientific Calculator) and item 6 (Blue Spiral Notebook)
        # Prof. Robert Jenkins (user_id=3, faculty): reported item 2 (Water Bottle), item 5 (Headphones), item 7 (Travel Mug)
        # Sarah Chen (user_id=4, student): reported item 3 (Silver Wrist Watch Seiko)
        # Marcus Taylor (user_id=5, student): reported item 4 (Black Leather Wallet)
        ownership_map = {
            1: 1,  # Scientific Calculator -> Rahul Verma
            2: 3,  # Water Bottle Hydro Flask -> Prof. Robert Jenkins
            3: 4,  # Silver Wrist Watch Seiko -> Sarah Chen
            4: 5,  # Black Leather Wallet -> Marcus Taylor
            5: 3,  # Sony Headphones -> Prof. Robert Jenkins
            6: 1,  # Blue Spiral Notebook -> Rahul Verma
            7: 3,  # Hydro Flask Travel Mug -> Prof. Robert Jenkins
        }
        for item_id, owner_id in ownership_map.items():
            cursor.execute(
                "UPDATE found_items SET user_id = ? WHERE found_item_id = ? AND user_id IS NULL;",
                (owner_id, item_id)
            )

        # Fallback for any other existing items: assign to primary admin (user_id=2)
        cursor.execute("UPDATE found_items SET user_id = 2 WHERE user_id IS NULL;")


def ensure_users_auth_schema() -> None:
    """
    Idempotently upgrades existing SQLite databases with authentication columns
    (password_hash, created_at) and backfills demo password hashes if missing.
    """
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cols = {row["name"] for row in cursor.execute("PRAGMA table_info(users);").fetchall()}

        if "password_hash" not in cols:
            cursor.execute("ALTER TABLE users ADD COLUMN password_hash TEXT NOT NULL DEFAULT '';")

        if "created_at" not in cols:
            cursor.execute("ALTER TABLE users ADD COLUMN created_at TEXT;")
            cursor.execute("UPDATE users SET created_at = CURRENT_TIMESTAMP WHERE created_at IS NULL;")

        cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);")

        # Backfill password hashes for any legacy/seeded accounts missing one
        users_without_pw = cursor.execute(
            "SELECT user_id, role FROM users WHERE password_hash IS NULL OR password_hash = '';"
        ).fetchall()
        for row in users_without_pw:
            default_pw = ADMIN_PASSWORD if row["role"] == "admin" else "student@123"
            cursor.execute(
                "UPDATE users SET password_hash = ? WHERE user_id = ?;",
                (generate_password_hash(default_pw), row["user_id"]),
            )


def get_internal_metadata() -> Dict[str, Any]:
    """
    Returns Physical/Internal level information for database inspection.
    """
    file_size_bytes = os.path.getsize(DATABASE_PATH) if os.path.exists(DATABASE_PATH) else 0
    file_size_kb = round(file_size_bytes / 1024, 2)

    with get_db_connection() as conn:
        cursor = conn.cursor()
        page_size = cursor.execute("PRAGMA page_size;").fetchone()[0]
        page_count = cursor.execute("PRAGMA page_count;").fetchone()[0]
        encoding = cursor.execute("PRAGMA encoding;").fetchone()[0]
        journal_mode = cursor.execute("PRAGMA journal_mode;").fetchone()[0]

        tables = cursor.execute("""
            SELECT name, sql FROM sqlite_master 
            WHERE type='table' AND name NOT LIKE 'sqlite_%';
        """).fetchall()

        table_info = []
        for t in tables:
            count = cursor.execute(f"SELECT COUNT(*) FROM {t['name']}").fetchone()[0]
            table_info.append({
                "name": t["name"],
                "row_count": count,
                "sql": t["sql"]
            })

    return {
        "file_name": "lost_and_found.db",
        "relative_path": "database/lost_and_found.db",
        "absolute_path": DATABASE_PATH,
        "file_size_kb": file_size_kb,
        "file_size_bytes": file_size_bytes,
        "page_size": page_size,
        "page_count": page_count,
        "encoding": encoding,
        "journal_mode": journal_mode,
        "tables": table_info
    }
