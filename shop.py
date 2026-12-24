"""The shop's two backends, one file, no dependencies. ROLE picks which one runs.

  ROLE=api       GET  /catalog.json          the products
                 GET  /cart/<id>             a customer's basket
                 POST /cart/<id>/<sku>       add one product to it
                 GET  /readyz                ready only while cart-db answers
  ROLE=checkout  POST /checkout/<id>         turn the basket into an order
                 GET  /orders/<order>        read an order back
                 GET  /healthz               the process is up

Baskets and orders are in cart-db (Redis). The password comes from the Secret
cart-db, as an environment variable, read once when the process starts.
"""
import json
import os
import socket
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROLE = os.environ["ROLE"]
PASSWORD = os.environ["REDIS_PASSWORD"]
HOST = os.environ.get("REDIS_HOST", "cart-db")
CATALOG = {"MUG-01": ("Mug", 9), "TEE-02": ("T-shirt", 19), "CAP-03": ("Cap", 15)}


class StoreError(Exception):
    pass


def redis(*command):
    """One command to Redis, on its own connection. Returns str, int, list or None."""
    def send(sock, parts):
        out = b"*%d\r\n" % len(parts)
        for p in parts:
            b = str(p).encode()
            out += b"$%d\r\n%s\r\n" % (len(b), b)
        sock.sendall(out)

    def read(f):
        line = f.readline()
        if not line.endswith(b"\r\n"):
            raise StoreError("cart-db closed the connection")
        kind, rest = line[:1], line[1:-2].decode()
        if kind == b"-":
            raise StoreError("cart-db: " + rest)
        if kind == b":":
            return int(rest)
        if kind == b"$":
            return None if rest == "-1" else f.read(int(rest) + 2)[:-2].decode()
        if kind == b"*":
            return [read(f) for _ in range(int(rest))]
        return rest

    try:
        with socket.create_connection((HOST, 6379), timeout=2) as sock, sock.makefile("rb") as f:
            send(sock, ("AUTH", PASSWORD))
            read(f)
            send(sock, command)
            return read(f)
    except OSError as e:
        raise StoreError(f"cart-db: {e}") from e


def basket(cart):
    flat = redis("HGETALL", f"cart:{cart}")
    return {sku: int(n) for sku, n in zip(flat[::2], flat[1::2])}


class Handler(BaseHTTPRequestHandler):
    def answer(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def handle_one(self, method):
        parts = self.path.strip("/").split("/")
        try:
            status, body = self.route(method, parts)
        except StoreError as e:
            print(f"{method} {self.path}: {e}", flush=True)
            status, body = 503, {"error": "store unavailable"}
        self.answer(status, body)

    def do_GET(self):
        self.handle_one("GET")

    def do_POST(self):
        self.handle_one("POST")

    def route(self, method, parts):
        if parts == ["healthz"]:
            return 200, {"status": "ok"}
        if ROLE == "api":
            if parts == ["readyz"]:
                redis("PING")
                return 200, {"status": "ready"}
            if parts == ["catalog.json"]:
                return 200, {"items": [{"sku": s, "name": n, "price": p} for s, (n, p) in CATALOG.items()]}
            if parts[0] == "cart" and len(parts) == 2 and method == "GET":
                return 200, {"cart": parts[1], "items": basket(parts[1])}
            if parts[0] == "cart" and len(parts) == 3 and method == "POST" and parts[2] in CATALOG:
                redis("HINCRBY", f"cart:{parts[1]}", parts[2], 1)
                return 200, {"cart": parts[1], "items": basket(parts[1])}
        if ROLE == "checkout":
            if parts[0] == "checkout" and len(parts) == 2 and method == "POST":
                items = basket(parts[1])
                if not items:
                    return 409, {"error": "the basket is empty"}
                order = uuid.uuid4().hex[:12]
                total = sum(CATALOG[s][1] * n for s, n in items.items())
                redis("SET", f"order:{order}", json.dumps({"order": order, "items": items, "total": total}))
                redis("DEL", f"cart:{parts[1]}")
                return 201, {"order": order, "items": items, "total": total}
            if parts[0] == "orders" and len(parts) == 2 and method == "GET":
                found = redis("GET", f"order:{parts[1]}")
                return (200, json.loads(found)) if found else (404, {"error": "no such order"})
        return 404, {"error": "not found"}

    def log_message(self, *args):
        pass


print(f"{ROLE} listening on :8080", flush=True)
ThreadingHTTPServer(("", 8080), Handler).serve_forever()
