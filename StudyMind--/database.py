"""Local student accounts and per-student planner snapshots."""

import hashlib
import hmac
import json
import re
import secrets
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB = Path(__file__).with_name("studymind_v2.db")


@contextmanager
def connection():
    con = sqlite3.connect(DB, timeout=10)
    con.row_factory = sqlite3.Row
    try:
        with con:
            yield con
    finally:
        con.close()


def init_db():
    with connection() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS students(
          id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE, password TEXT,
          recovery TEXT, version INTEGER DEFAULT 1, data TEXT DEFAULT '{}');
        CREATE TABLE IF NOT EXISTS plans(
          id INTEGER PRIMARY KEY, owner INTEGER, created TEXT, snapshot TEXT);
        """)


def digest(value, stored=None):
    salt = bytes.fromhex(stored.split(":")[0]) if stored else secrets.token_bytes(16)
    key = hashlib.pbkdf2_hmac("sha256", value.encode(), salt, 600000)
    return salt.hex() + ":" + key.hex()


def check(value, stored):
    return hmac.compare_digest(digest(value, stored), stored)


def credentials(password, confirm):
    if len(password.strip()) < 8 or len(password) > 128:
        raise ValueError("Use 8 to 128 characters for your password.")
    if password != confirm:
        raise ValueError("Passwords do not match.")
    code = secrets.token_hex(12).upper()
    return digest(password), digest(code), code


def register(name, email, password, confirm):
    email = email.strip().lower()
    if not name.strip() or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise ValueError("Enter your name and a valid email address.")
    pwd, recovery, code = credentials(password, confirm)
    try:
        with connection() as con:
            con.execute(
                "INSERT INTO students(name,email,password,recovery) VALUES(?,?,?,?)",
                (name.strip(), email, pwd, recovery),
            )
    except sqlite3.IntegrityError:
        raise ValueError(
            "This email is already registered. Log in or use Forgot Password."
        )
    return code


def lookup(email):
    with connection() as con:
        return con.execute(
            "SELECT * FROM students WHERE email=?", (email.strip().lower(),)
        ).fetchone()


def login(email, password):
    row = lookup(email)
    if not row or not check(password, row["password"]):
        raise ValueError("Incorrect email or password.")
    return row["id"], row["version"]


def reset(email, code, password, confirm):
    row = lookup(email)
    if not row or not check(code.strip().upper(), row["recovery"]):
        raise ValueError("Email or recovery code is incorrect.")
    pwd, recovery, new_code = credentials(password, confirm)
    with connection() as con:
        if not con.execute(
            """UPDATE students SET password=?, recovery=?, version=version+1
                WHERE id=? AND version=?""",
            (pwd, recovery, row["id"], row["version"]),
        ).rowcount:
            raise ValueError("This recovery code has expired.")
    return new_code


def student(uid, version):
    with connection() as con:
        return con.execute(
            "SELECT name,email,data FROM students WHERE id=? AND version=?",
            (uid, version),
        ).fetchone()


def save(uid, name, data):
    with connection() as con:
        con.execute(
            "UPDATE students SET name=?,data=? WHERE id=?",
            (name, json.dumps(data), uid),
        )


def add_plan(uid, created, snapshot):
    with connection() as con:
        con.execute(
            "INSERT INTO plans(owner,created,snapshot) VALUES(?,?,?)",
            (uid, created, json.dumps(snapshot)),
        )


def history(uid):
    with connection() as con:
        return con.execute(
            "SELECT id,created FROM plans WHERE owner=? ORDER BY id DESC", (uid,)
        ).fetchall()


def plan(uid, pid):
    with connection() as con:
        row = con.execute(
            "SELECT snapshot FROM plans WHERE owner=? AND id=?", (uid, pid)
        ).fetchone()
        return json.loads(row[0]) if row else None


def remove(uid, pid):
    with connection() as con:
        con.execute("DELETE FROM plans WHERE owner=? AND id=?", (uid, pid))
