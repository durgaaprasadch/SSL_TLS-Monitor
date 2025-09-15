import sqlite3
import json

DB_FILE = "ssl_monitor.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS cert_scans (
        domain TEXT,
        issuer TEXT,
        expiry_date TEXT,
        days_left INTEGER,
        issues TEXT,
        hsts INTEGER,
        x_frame INTEGER,
        csp INTEGER,
        x_content_type INTEGER,
        tls_version TEXT,
        https_redirect INTEGER,
        scanned_at TEXT
    )''')
    conn.commit()
    conn.close()

def save_scan(domain, issuer, expiry, days_left, issues, headers, tls_version, https_redirect, scanned_at):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO cert_scans VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (
        domain,
        issuer,
        str(expiry),
        days_left,
        json.dumps(issues),
        int(headers.get("hsts", False)),
        int(headers.get("x_frame", False)),
        int(headers.get("csp", False)),
        int(headers.get("x_content_type", False)),
        tls_version,
        int(https_redirect),
        scanned_at
    ))
    conn.commit()
    conn.close()

def get_latest_scans(limit=10):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cert_scans ORDER BY scanned_at DESC LIMIT ?", (limit,))
    rows = cursor.fetchall()
    conn.close()

    scans = []
    for row in rows:
        scans.append({
            "domain": row[0],
            "issuer": row[1],
            "expiry_date": row[2],
            "days_left": row[3],
            "issues": json.loads(row[4]),
            "hsts": bool(row[5]),
            "x_frame": bool(row[6]),
            "csp": bool(row[7]),
            "x_content_type": bool(row[8]),
            "tls_version": row[9],
            "https_redirect": bool(row[10]),
            "scanned_at": row[11]
        })
    return scans
