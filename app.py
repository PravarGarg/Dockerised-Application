import os
from http.server import BaseHTTPRequestHandler, HTTPServer

name = os.getenv("NAME", "World")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(f"Hello {name} from a container!\n".encode())

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()