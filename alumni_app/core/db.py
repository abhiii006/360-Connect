import os
import certifi
import streamlit as st
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

def _sec(name, default=None):
    try:
        val = st.secrets.get(name, None)
        if val not in (None, ""):
            return val
    except Exception:
        pass
    return os.getenv(name, default)

MYSQL_USER = _sec("MYSQL_USER", "alumni_user")
MYSQL_PASS = _sec("MYSQL_PASS", "StrongPass@123")
MYSQL_HOST = _sec("MYSQL_HOST", "127.0.0.1")
MYSQL_DB   = _sec("MYSQL_DB", "alumni_db")
MYSQL_PORT = int(_sec("MYSQL_PORT", 3306))

def _build_ssl_args(host: str, port: int) -> dict:
    ssl_setting = str(_sec("MYSQL_SSL", "") or "").strip().lower()
    if ssl_setting in ("0", "false", "no", "off"):
        return {}
    ssl_ca = _sec("MYSQL_SSL_CA", "")
    if ssl_ca:
        return {"ssl": {"ca": ssl_ca}}
    is_local = host in ("127.0.0.1", "localhost", "mysql_db")
    if ssl_setting in ("1", "true", "yes", "on") or port == 4000 or not is_local:
        return {"ssl": {"ca": certifi.where()}}
    return {}

MYSQL_URL = URL.create(
    "mysql+pymysql",
    username=MYSQL_USER,
    password=MYSQL_PASS,
    host=MYSQL_HOST,
    port=MYSQL_PORT,
    database=MYSQL_DB,
    query={"charset": "utf8mb4"},
)

engine = create_engine(
    MYSQL_URL,
    pool_pre_ping=True,
    pool_recycle=280,
    connect_args=_build_ssl_args(MYSQL_HOST, MYSQL_PORT),
)

def db_exec(stmt, params=None):
    params = params or {}
    with engine.begin() as conn:
        return conn.execute(text(stmt), params)

def db_fetchall(stmt, params=None):
    params = params or {}
    with engine.begin() as conn:
        return conn.execute(text(stmt), params).fetchall()

def db_fetchone(stmt, params=None):
    params = params or {}
    with engine.begin() as conn:
        return conn.execute(text(stmt), params).fetchone()
