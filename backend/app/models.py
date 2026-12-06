"""Only this module owns SQLite connections and schema creation."""
import os, sqlite3
from contextlib import contextmanager
from pathlib import Path
from datetime import datetime, timezone
ROOT = Path(__file__).resolve().parents[2]
DB = Path(os.getenv('SKILLS_DB', ROOT / 'data/app.sqlite3'))
def now(): return datetime.now(timezone.utc).isoformat()
@contextmanager
def connect():
    db=sqlite3.connect(DB, timeout=5)
    db.row_factory=sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    try:
        with db:
            yield db
    finally:
        db.close()

def initialize():
    DB.parent.mkdir(parents=True, exist_ok=True)
    with connect() as db:
        db.executescript('''
        CREATE TABLE IF NOT EXISTS conversations(id TEXT PRIMARY KEY,created_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS messages(seq INTEGER PRIMARY KEY AUTOINCREMENT,id TEXT UNIQUE NOT NULL,conversation_id TEXT NOT NULL REFERENCES conversations(id),request_id TEXT NOT NULL,role TEXT NOT NULL,content TEXT NOT NULL,created_at TEXT NOT NULL,status TEXT NOT NULL,mode TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS requests(id TEXT PRIMARY KEY,conversation_id TEXT NOT NULL REFERENCES conversations(id),content TEXT NOT NULL,status TEXT NOT NULL,error_code TEXT,answer TEXT,mode TEXT NOT NULL,citations TEXT NOT NULL DEFAULT '[]');
        CREATE TABLE IF NOT EXISTS sessions(id TEXT PRIMARY KEY,demo_user_id TEXT NOT NULL DEFAULT 'fictional-demo',started_at TEXT NOT NULL,ended_at TEXT,active_ms INTEGER NOT NULL,paused_ms INTEGER NOT NULL,status TEXT NOT NULL,skill_version TEXT NOT NULL DEFAULT '4-6-v1');
        CREATE TABLE IF NOT EXISTS preferences(id TEXT PRIMARY KEY,fewer_words INTEGER NOT NULL,motion_enabled INTEGER NOT NULL,updated_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS provider_budget(id TEXT PRIMARY KEY,calls INTEGER NOT NULL);
        ''')
        session_columns={r[1] for r in db.execute('PRAGMA table_info(sessions)')}
        if 'entry_ms' not in session_columns:db.execute('ALTER TABLE sessions ADD COLUMN entry_ms INTEGER')
        if 'delay_ms' not in session_columns:db.execute('ALTER TABLE sessions ADD COLUMN delay_ms INTEGER NOT NULL DEFAULT 0')
        columns={r[1] for r in db.execute('PRAGMA table_info(requests)')}
        if 'trace' not in columns:db.execute("ALTER TABLE requests ADD COLUMN trace TEXT NOT NULL DEFAULT '{}'")

def rows(sql, params=()):
    with connect() as db: return [dict(r) for r in db.execute(sql,params)]
