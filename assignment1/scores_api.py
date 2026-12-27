"""A small API that serves made-up test scores for Task 2.

Start it with: python scores_api.py
Then open:     http://127.0.0.1:8000/students
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

SCORES_FILE = Path(__file__).parent / "data" / "students.json"


class ScoresAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        """Runs each time someone requests a page."""
        if self.path != "/students":
            self.send_error(404)  # 404 means "not found"
            return
        self.send_response(200)  # 200 means "OK"
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(SCORES_FILE.read_bytes())


if __name__ == "__main__":
    print("Serving http://127.0.0.1:8000/students (press Ctrl+C to stop)")
    HTTPServer(("127.0.0.1", 8000), ScoresAPI).serve_forever()
