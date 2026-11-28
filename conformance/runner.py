#!/usr/bin/env python3
"""Semantic conformance runner for the DRAFT contract (stdlib only).

  runner.py                 start the in-process MOCK and run every check against it
  runner.py --base-url URL  run the checks that need no mock control against a service at URL (e.g. http://host:8080/v0.1)

Every result is labelled with its target (MOCK or the URL). A check that needs the mock-only control endpoint or mock credentials is
SKIPPED against another service, and any skip exits 4 (incomplete), never 0. A pass here is evidence about the DRAFT
semantics only: it is not approval, not security validation and, against the mock, not evidence about any service.
Exit codes: 0 all passed, 1 a check failed, 4 incomplete.
"""
import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "conformance"))
import validate_fixtures as V  # noqa: E402
import mock_service as M  # noqa: E402

SPEC = {"spec": {"type": "example.type", "schema_version": "1.0", "payload": {}}}
OK_TOKEN = "fake-test-credential"


class Client:
    def __init__(self, base, mock_control):
        self.base, self.mock_control = base, mock_control

    def call(self, method, path, body=None, token=OK_TOKEN, key=None, root=False):
        url = (self.base.rsplit("/", 1)[0] if root else self.base) + path
        h = {"Content-Type": "application/json"}
        if token:
            h["Authorization"] = "Bearer " + token
        if key:
            h["Idempotency-Key"] = key
        req = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(), headers=h, method=method)
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read() or b"null")
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read() or b"null")


def schema_errors(name, value):
    return V.validate(ROOT, V.load_schema(ROOT, name), value)


def expect_error(res, status, code, category):
    s, b = res
    e = schema_errors("error.schema.json", b) if isinstance(b, dict) else ["not an object"]
    assert s == status and not e and b["code"] == code and b["category"] == category, (s, b, e)
    assert OK_TOKEN not in b["message"], "error message echoes a credential"


def checks(c):
    n = [0]

    def job(key=None, body=SPEC):
        n[0] += 1
        s, b = c.call("POST", "/jobs", body, key=key or f"k-{n[0]}-{id(c)}")
        assert s == 202 and not schema_errors("job.schema.json", b) and b["state"] == "ACCEPTED", (s, b)
        return b

    def submit_valid():
        job()

    def submit_needs_key():
        expect_error(c.call("POST", "/jobs", SPEC), 400, "INVALID_REQUEST", "client")

    def idem_replay():
        a = job(key="replay")
        assert job(key="replay")["job_id"] == a["job_id"]

    def idem_conflict():
        job(key="conflict")
        other = {"spec": {"type": "other", "schema_version": "1.0", "payload": {}}}
        expect_error(c.call("POST", "/jobs", other, key="conflict"), 409, "IDEMPOTENCY_CONFLICT", "conflict")

    def bad_envelope_rejected():
        for spec in ({"type": "Bad.Type", "schema_version": "1.0", "payload": {}},
                     {"type": "ok.type", "schema_version": "01.0", "payload": {}},
                     {"type": "ok.type", "schema_version": "1.0.0", "payload": {}}):
            n[0] += 1
            expect_error(c.call("POST", "/jobs", {"spec": spec}, key=f"bad-{n[0]}-{id(c)}"), 400, "INVALID_REQUEST", "client")

    def duplicate_key_rejected():
        n[0] += 1
        raw = b'{"spec": {"type": "a.b", "schema_version": "1.0", "payload": {}, "type": "c.d"}}'
        req = urllib.request.Request(c.base + "/jobs", data=raw, method="POST", headers={
            "Content-Type": "application/json", "Authorization": "Bearer " + OK_TOKEN, "Idempotency-Key": f"dup-{n[0]}-{id(c)}"})
        try:
            urllib.request.urlopen(req)
            raise AssertionError("duplicate object key was accepted")
        except urllib.error.HTTPError as e:
            expect_error((e.code, json.loads(e.read())), 400, "INVALID_REQUEST", "client")

    def equivalent_requests_replay():
        def post(body_text):
            req = urllib.request.Request(c.base + "/jobs", data=body_text.encode(), method="POST", headers={
                "Content-Type": "application/json", "Authorization": "Bearer " + OK_TOKEN, "Idempotency-Key": "equiv-" + str(id(c))})
            try:
                with urllib.request.urlopen(req) as r:
                    return r.status, json.loads(r.read())
            except urllib.error.HTTPError as e:
                return e.code, json.loads(e.read())
        s1, a = post('{"spec": {"type": "a.b", "schema_version": "1.0", "payload": {"x": 1, "y": [1, 2]}}}')
        s2, b = post('{"spec": {"payload": {"y": [1, 2], "x": 1.0}, "schema_version": "1.0", "type": "a.b"}}')
        assert s1 == s2 == 202 and a["job_id"] == b["job_id"], (s1, s2, a, b)
        s3, d = post('{"spec": {"type": "a.b", "schema_version": "1.0", "payload": {"x": 1, "y": [2, 1]}}}')
        assert s3 == 409 and d["code"] == "IDEMPOTENCY_CONFLICT", (s3, d)

    def null_differs_from_missing():
        a = {"spec": {"type": "n.t", "schema_version": "1.0", "payload": {"a": None}}}
        b = {"spec": {"type": "n.t", "schema_version": "1.0", "payload": {}}}
        job(key="null-vs-missing", body=a)
        expect_error(c.call("POST", "/jobs", b, key="null-vs-missing"), 409, "IDEMPOTENCY_CONFLICT", "conflict")

    def get_and_unknown():
        j = job()
        s, b = c.call("GET", "/jobs/" + j["job_id"])
        assert s == 200 and b["job_id"] == j["job_id"] and not schema_errors("job.schema.json", b)
        expect_error(c.call("GET", "/jobs/does-not-exist"), 404, "JOB_NOT_FOUND", "client")

    def auth_unauthenticated():
        expect_error(c.call("GET", "/jobs/x", token=None), 401, "UNAUTHENTICATED", "auth")

    def auth_expired():
        expect_error(c.call("GET", "/jobs/x", token=M.EXPIRED), 401, "CREDENTIAL_EXPIRED", "auth")

    def auth_denied():
        expect_error(c.call("GET", "/jobs/x", token=M.DENIED), 403, "PERMISSION_DENIED", "authz")

    def result_before_success():
        expect_error(c.call("GET", "/jobs/" + job()["job_id"] + "/result"), 409, "INVALID_STATE", "conflict")

    def cancel_is_a_request():
        j = job()
        s, b = c.call("POST", f"/jobs/{j['job_id']}/cancel")
        assert s == 200 and b["state"] in ("CANCEL_REQUESTED", "CANCELLED"), b

    def full_lifecycle():
        j = job()
        for want in ("RUNNING", "SUCCEEDED"):
            s, b = c.call("POST", "/_mock/advance/" + j["job_id"], root=True)
            assert s == 200 and b["state"] == want, (s, b)
        s, r = c.call("GET", f"/jobs/{j['job_id']}/result")
        assert s == 200 and not schema_errors("job-result.schema.json", r) and r["job_id"] == j["job_id"], (s, r)

    def cancel_terminal_unchanged():
        j = job()
        for _ in range(2):
            c.call("POST", "/_mock/advance/" + j["job_id"], root=True)
        s, b = c.call("POST", f"/jobs/{j['job_id']}/cancel")
        assert s == 200 and b["state"] == "SUCCEEDED", (s, b)

    def cancel_completes():
        j = job()
        c.call("POST", f"/jobs/{j['job_id']}/cancel")
        s, b = c.call("POST", "/_mock/advance/" + j["job_id"], root=True)
        assert s == 200 and b["state"] == "CANCELLED", (s, b)

    def cancel_race_keeps_completion():
        j = job()
        c.call("POST", f"/jobs/{j['job_id']}/cancel")
        s, b = c.call("POST", "/_mock/advance/" + j["job_id"] + "?to=SUCCEEDED", root=True)
        assert s == 200 and b["state"] == "SUCCEEDED", (s, b)
        s, b = c.call("POST", f"/jobs/{j['job_id']}/cancel")
        assert s == 200 and b["state"] == "SUCCEEDED", (s, b)

    free = [submit_valid, submit_needs_key, idem_replay, idem_conflict, bad_envelope_rejected, duplicate_key_rejected,
            equivalent_requests_replay, null_differs_from_missing, get_and_unknown, auth_unauthenticated,
            result_before_success, cancel_is_a_request]
    # auth_expired and auth_denied use the mock's fake placeholder credentials, so they only apply to the mock.
    needs_control = [auth_expired, auth_denied, full_lifecycle, cancel_terminal_unchanged, cancel_completes,
                     cancel_race_keeps_completion]
    return free, needs_control


def run(base, label, mock_control):
    c = Client(base, mock_control)
    free, ctl = checks(c)
    results = []
    for f in free + ctl:
        if f in ctl and not mock_control:
            results.append((f.__name__, "SKIPPED", "needs the mock-only control endpoint or mock credentials"))
            continue
        try:
            f()
            results.append((f.__name__, "PASS", ""))
        except Exception as e:  # noqa: BLE001 - report any failure of a check
            results.append((f.__name__, "FAIL", f"{type(e).__name__}: {e}"))
    for name, st, why in results:
        print(f"[{label}] {st:7} {name} {why}".rstrip())
    failed = any(r[1] == "FAIL" for r in results)
    skipped = any(r[1] == "SKIPPED" for r in results)
    print(f"runner: target {label}; DRAFT semantics only, not approval. "
          + ("FAIL" if failed else "INCOMPLETE (skipped checks)" if skipped else "PASS"))
    return 1 if failed else 4 if skipped else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base-url")
    a = ap.parse_args(argv)
    if a.base_url:
        return run(a.base_url.rstrip("/"), a.base_url, False)
    srv, url = M.serve()
    try:
        return run(url + M.PREFIX, "MOCK", True)
    finally:
        srv.shutdown()


if __name__ == "__main__":
    sys.exit(main())
