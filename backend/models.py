"""Database access layer — all SQL lives here, nowhere else."""
import sqlite3, os, logging

DB_PATH = os.environ.get("DB_PATH", "tasks.db")
logger = logging.getLogger(__name__)


def get_connection():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def init_db():
    with get_connection() as con:
        schema = os.path.join(os.path.dirname(__file__), "schema.sql")
        with open(schema) as f:
            con.executescript(f.read())
    logger.info("Database initialised at %s", DB_PATH)


def get_all_tasks():
    with get_connection() as con:
        rows = con.execute(
            "SELECT * FROM tasks ORDER BY created_at DESC"
        ).fetchall()
    return [dict(r) for r in rows]


def get_task_by_id(task_id: int):
    with get_connection() as con:
        row = con.execute(
            "SELECT * FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()
    return dict(row) if row else None


def create_task(title: str, priority: str = "medium"):
    with get_connection() as con:
        cur = con.execute(
            "INSERT INTO tasks (title, priority) VALUES (?, ?)",
            (title.strip(), priority),
        )
        row = con.execute(
            "SELECT * FROM tasks WHERE id = ?", (cur.lastrowid,)
        ).fetchone()
    logger.info("Task created id=%s title=%r", row["id"], row["title"])
    return dict(row)


def toggle_task(task_id):
    con = get_connection()
    con.execute("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    con.commit()
    row = con.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    con.close()
    if row is None:
        return None
    return dict(row)

def delete_task(task_id: int):
    with get_connection() as con:
        affected = con.execute(
            "DELETE FROM tasks WHERE id = ?", (task_id,)
        ).rowcount
    logger.info("Task deleted id=%s found=%s", task_id, bool(affected))
    return affected > 0