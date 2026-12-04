"""Local SQL-injection teaching demo. Never expose this server to a network.

Run with: python app.py
Open:     http://127.0.0.1:8000/

/vulnerable?id=... intentionally concatenates SQL for a safe, read-only demo.
/safe?id=... shows the parameterized correction.
"""

import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit

HOST = "127.0.0.1"  # Loopback only; do not change for a public deployment.
PORT = 8000


def create_db():
    """Create an in-memory database with fictional, non-sensitive records."""
    db = sqlite3.connect(":memory:")
    db.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, role TEXT)"
    )
    db.executemany(
        "INSERT INTO users (id, username, role) VALUES (?, ?, ?)",
        [
            (1, "alice_demo", "student"),
            (2, "bob_demo", "reviewer"),
            (3, "casey_demo", "admin-demo-only"),
        ],
    )
    return db


def lookup_vulnerable(db, user_id):
    """INTENTIONALLY VULNERABLE: do not use this query pattern in real apps."""
    sql = (
        "SELECT id, username, role FROM users WHERE id = "
        + str(user_id)
    )
    return db.execute(sql).fetchall()


def lookup_safe(db, user_id):
    """Safe version: bind user input as a value, never as SQL syntax."""
    return db.execute(
        "SELECT id, username, role FROM users WHERE id = ?", (user_id,)
    ).fetchall()


class DemoHandler(BaseHTTPRequestHandler):
    db = None

    def do_GET(self):
        request = urlsplit(self.path)
        if request.path == "/":
            body = (
                "Local SQL injection teaching demo.\n"
                "Try /vulnerable?id=1 or /safe?id=1.\n"
                "For the controlled demonstration, use the payload shown in app.py.\n"
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if request.path not in ("/vulnerable", "/safe"):
            self.send_error(404, "Use /, /vulnerable, or /safe")
            return

        user_id = parse_qs(request.query).get("id", [""])[0]
        try:
            if request.path == "/vulnerable":
                rows = lookup_vulnerable(self.db, user_id)
            else:
                rows = lookup_safe(self.db, user_id)
        except sqlite3.Error:
            self.send_error(400, "Invalid demo query")
            return

        body = json.dumps(
            [dict(zip(("id", "username", "role"), row)) for row in rows]
        ).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        # Keep the local teaching demo output uncluttered.
        return


def main():
    DemoHandler.db = create_db()
    server = HTTPServer((HOST, PORT), DemoHandler)
    print(f"Local demo listening at http://{HOST}:{PORT}/ (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping demo.")
    finally:
        server.server_close()
        DemoHandler.db.close()


if __name__ == "__main__":
    main()
