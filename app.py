from http.server import BaseHTTPRequestHandler, HTTPServer
import os

DATA_PATH = os.getenv("DATA_PATH", "/data/message.txt")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            with open(DATA_PATH, "r", encoding="utf-8") as f:
                message = f.read()
        except FileNotFoundError:
            message = "Hello from Docker (no message file yet)!\n"

        self.send_response(200)
        self.end_headers()
        self.wfile.write(message.encode("utf-8"))

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    server = HTTPServer(("0.0.0.0", port), Handler)
    print(f"Starting server on port {port}, reading {DATA_PATH}")
    server.serve_forever()
