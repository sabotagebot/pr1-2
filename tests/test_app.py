"""Базові функціональні тести застосунку (етап CI build & test)."""
import os
import sys

os.environ.setdefault("DB_PATH", "demo.sqlite3")
os.environ.setdefault("SECRET_KEY", "test")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

import db as _db  # noqa: E402,F401  ініціалізує demo.sqlite3 при імпорті
from app import app  # noqa: E402


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_index():
    assert client().get("/").status_code == 200


def test_search_ok():
    r = client().get("/search?q=demo")
    assert r.status_code == 200


def test_profile_requires_login():
    # без сесії /profile перенаправляє на /login (AUTH-1)
    r = client().get("/profile")
    assert r.status_code in (301, 302)
    assert "/login" in r.headers.get("Location", "")


def test_login_rejects_bad_credentials():
    r = client().post("/login", data={"username": "alice", "password": "wrong"})
    assert r.status_code == 200
    assert b"Invalid credentials" in r.data
