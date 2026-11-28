#!/usr/bin/env python3
"""MOCK of the DRAFT Control Plane API (stdlib only). Not an implementation, not a reference, not for production.

It exists only so the conformance runner can exercise the draft semantics. It keeps state in memory, uses fake
placeholder credentials and every response carries the header X-Kritva-Mock: true. Job progress is driven by the
mock-only control endpoint POST /_mock/advance/{job_id}, which is not part of the contract. With ?to=SUCCEEDED or ?to=FAILED it completes a job whose cancellation was requested (the draft cancel race).
"""
import json
import re
import threading
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PREFIX = "/v0.1"
# Fake placeholders, not real credentials: any other bearer value is accepted as valid.
EXPIRED, DENIED = "mock-expired-credential", "mock-denied-credential"
NEXT = {"ACCEPTED": "RUNNING", "RUNNING": "SUCCEEDED", "CANCEL_REQUESTED": "CANCELLED"}
TERMINAL = {"SUCCEEDED", "FAILED", "CANCELLED"}


TYPE = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*$")
VERSION = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")


def no_duplicates(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise ValueError("duplicate key " + k)
        d[k] = v
    return d


def canon(v):
    """Comparison form: integral numbers equal (RFC 8785 style); key order is ignored by sort_keys."""
    if isinstance(v, float) and v.is_integer():
        return int(v)
    if isinstance(v, dict):
        return {k: canon(x) for k, x in v.items()}
    if isinstance(v, list):
        return [canon(x) for x in v]
    return v


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class State:
    def __init__(self):
        self.lock = threading.Lock()
        self.jobs = {}
        self.keys = {}


def make_handler(state):
    class H(BaseHTTPRequestHandler):
        server_version = "kritva-mock"

        def log_message(self, *a):
            pass

        def send(self, code, body):
            data = json.dumps(body).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Kritva-Mock", "true")
            self.end_headers()
            self.wfile.write(data)

        def error(self, code, ecode, cat, retryable, message):
            self.send(code, {"code": ecode, "category": cat, "retryable": retryable,
                             "correlation_id": uuid.uuid4().hex, "message": message})

        def auth(self):
            h = self.headers.get("Authorization", "")
            if not h.startswith("Bearer ") or not h[7:]:
                self.error(401, "UNAUTHENTICATED", "auth", False, "A credential is required.")
            elif h[7:] == EXPIRED:
                self.error(401, "CREDENTIAL_EXPIRED", "auth", False, "The credential has expired.")
            elif h[7:] == DENIED:
                self.error(403, "PERMISSION_DENIED", "authz", False, "The request is not permitted.")
            else:
                return True
            return False

        def body(self):
            try:
                return json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"null", object_pairs_hook=no_duplicates)
            except ValueError:
                return None

        def route(self, method):
            path = self.path.split("?")[0]
            if path.startswith("/_mock/advance/") and method == "POST":
                with state.lock:
                    j = state.jobs.get(path.rsplit("/", 1)[1])
                    to = self.path.partition("?to=")[2]
                    if not j or j["state"] not in NEXT or (to and not (j["state"] == "CANCEL_REQUESTED" and to in ("SUCCEEDED", "FAILED"))):
                        return self.error(409, "INVALID_STATE", "conflict", False, "Nothing to advance.")
                    j["state"], j["updated_at"] = to or NEXT[j["state"]], now()
                    return self.send(200, j)
            if not path.startswith(PREFIX + "/jobs"):
                return self.error(404, "INVALID_REQUEST", "client", False, "Unknown path.")
            if not self.auth():
                return
            parts = path[len(PREFIX):].strip("/").split("/")
            with state.lock:
                if parts == ["jobs"] and method == "POST":
                    return self.submit()
                j = state.jobs.get(parts[1]) if len(parts) > 1 else None
                if len(parts) > 1 and j is None:
                    return self.error(404, "JOB_NOT_FOUND", "client", False, "No such job.")
                if len(parts) == 2 and method == "GET":
                    return self.send(200, j)
                if len(parts) == 3 and parts[2] == "cancel" and method == "POST":
                    if j["state"] in ("ACCEPTED", "RUNNING"):
                        j["state"], j["updated_at"] = "CANCEL_REQUESTED", now()
                    return self.send(200, j)
                if len(parts) == 3 and parts[2] == "result" and method == "GET":
                    if j["state"] != "SUCCEEDED":
                        return self.error(409, "INVALID_STATE", "conflict", False, "The job has not succeeded.")
                    return self.send(200, {"job_id": j["job_id"], "result": {"type": "mock.result", "schema_version": "1.0", "payload": {}}})
            self.error(404, "INVALID_REQUEST", "client", False, "Unknown operation.")

        def submit(self):
            key = self.headers.get("Idempotency-Key", "")
            req = self.body()
            if not key or not isinstance(req, dict) or not isinstance(req.get("spec"), dict):
                return self.error(400, "INVALID_REQUEST", "client", False, "An idempotency key and a spec are required.")
            spec = req["spec"]
            if not (isinstance(spec.get("type"), str) and TYPE.match(spec["type"]) and len(spec["type"]) <= 128
                    and isinstance(spec.get("schema_version"), str) and VERSION.match(spec["schema_version"])
                    and isinstance(spec.get("payload"), dict)):
                return self.error(400, "INVALID_REQUEST", "client", False, "The spec envelope is not valid.")
            canon_req = json.dumps(canon(req), sort_keys=True)
            if key in state.keys:
                job_id, first = state.keys[key]
                if first != canon_req:
                    return self.error(409, "IDEMPOTENCY_CONFLICT", "conflict", False, "The key was used with a different request.")
                return self.send(202, state.jobs[job_id])
            job = {"job_id": "job-" + uuid.uuid4().hex[:12], "state": "ACCEPTED", "created_at": now(),
                   "updated_at": now(), "spec": req["spec"]}
            state.jobs[job["job_id"]] = job
            state.keys[key] = (job["job_id"], canon_req)
            self.send(202, job)

        def do_GET(self):
            self.route("GET")

        def do_POST(self):
            self.route("POST")

    return H


def serve(host="127.0.0.1", port=0):
    """Start the mock on a background thread; return (server, base_url)."""
    srv = ThreadingHTTPServer((host, port), make_handler(State()))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://{host}:{srv.server_address[1]}"


if __name__ == "__main__":
    s, url = serve(port=8080)
    print(f"MOCK Control Plane API (DRAFT, not an implementation) at {url}{PREFIX}; Ctrl-C to stop")
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        s.shutdown()
