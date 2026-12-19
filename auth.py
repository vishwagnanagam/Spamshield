import hashlib, hmac, os, re
import database

def _h(pw, salt):
    return hashlib.pbkdf2_hmac("sha256", pw.encode(), bytes.fromhex(salt), 200_000).hex()

def register(username, password):
    u = username.strip()
    if not re.fullmatch(r"[A-Za-z0-9_]{3,30}", u):
        raise ValueError("Username must be 3-30 letters, numbers or underscores.")
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters.")
    if database.get_user(u):
        raise ValueError("That username is already taken.")
    salt = os.urandom(16).hex()
    database.add_user(u, salt, _h(password, salt))
    return login(u, password)

def login(username, password):
    row = database.get_user(username.strip())
    if row and hmac.compare_digest(row["pw_hash"], _h(password, row["salt"])):
        return {"id": row["id"], "username": row["username"]}
    return None
