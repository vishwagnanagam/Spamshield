import sqlite3, json, os
from datetime import datetime
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scamshield.db")

def _c():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c

def init_db():
    with _c() as c:
        c.executescript("""
CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE NOT NULL, salt TEXT NOT NULL, pw_hash TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS analyses(id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL DEFAULT 0, kind TEXT, content TEXT, risk_level TEXT, risk_score INTEGER, category TEXT, result TEXT, created_at TEXT NOT NULL);
""")

def add_user(username, salt, pw_hash):
    with _c() as c:
        c.execute("INSERT INTO users(username,salt,pw_hash,created_at) VALUES(?,?,?,?)", (username, salt, pw_hash, datetime.now().isoformat(timespec="seconds")))

def get_user(username):
    with _c() as c:
        return c.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()

def save_analysis(uid, kind, content, result):
    with _c() as c:
        cur = c.execute("INSERT INTO analyses(user_id,kind,content,risk_level,risk_score,category,result,created_at) VALUES(?,?,?,?,?,?,?,?)",
            (uid, kind, content, result["risk_level"], result["risk_score"], result["category"], json.dumps(result), datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        return cur.lastrowid

def list_analyses(uid, q="", level="All"):
    sql, args = "SELECT * FROM analyses WHERE user_id=?", [uid]
    if q.strip():
        sql += " AND (content LIKE ? OR category LIKE ?)"; args += [f"%{q.strip()}%"] * 2
    if level != "All":
        sql += " AND risk_level=?"; args.append(level)
    with _c() as c:
        rows = c.execute(sql + " ORDER BY id DESC", args).fetchall()
    return [dict(r, result=json.loads(r["result"])) for r in rows]

def delete_analysis(uid, aid):
    with _c() as c:
        c.execute("DELETE FROM analyses WHERE id=? AND user_id=?", (aid, uid))

def stats(uid):
    with _c() as c:
        rows = c.execute("SELECT risk_level, category, COUNT(*) n FROM analyses WHERE user_id=? GROUP BY risk_level, category", (uid,)).fetchall()
    s = {"total": 0, "Low": 0, "Medium": 0, "High": 0, "categories": {}}
    for r in rows:
        s["total"] += r["n"]; s[r["risk_level"]] = s.get(r["risk_level"], 0) + r["n"]
        s["categories"][r["category"]] = s["categories"].get(r["category"], 0) + r["n"]
    return s
