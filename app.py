import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        routes = {"/healthz": {"status": "ok"}, "/hello": {"message": "hello"}}
        path = urlsplit(self.path).path
        body = json.dumps(routes.get(path, {"error": "not found"})).encode()
        self.send_response(200 if path in routes else 404)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
