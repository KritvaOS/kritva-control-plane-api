import json, sys, tempfile, unittest, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_fixtures as V  # noqa: E402


class Validator(unittest.TestCase):
    def schema(self, n):
        return V.load_schema(ROOT, n)

    def test_repository_fixtures_pass(self):
        count, problems = V.run(ROOT)
        self.assertEqual(problems, [])
        self.assertGreaterEqual(count, 10)

    def test_rejects_wrong_type_missing_and_extra(self):
        s = self.schema("error.schema.json")
        good = {"code": "X", "category": "auth", "retryable": True, "correlation_id": "c", "message": ""}
        self.assertEqual(V.validate(ROOT, s, good), [])
        self.assertTrue(V.validate(ROOT, s, dict(good, retryable=1)))  # a bool is required, not an int
        self.assertTrue(V.validate(ROOT, s, {k: v for k, v in good.items() if k != "code"}))
        self.assertTrue(V.validate(ROOT, s, dict(good, extra=1)))
        self.assertTrue(V.validate(ROOT, s, []))

    def test_follows_ref_to_envelope(self):
        s = self.schema("submit-job-request.schema.json")
        self.assertEqual(V.validate(ROOT, s, {"spec": {"type": "t", "schema_version": "1.0", "payload": {}}}), [])
        self.assertTrue(V.validate(ROOT, s, {"spec": {"type": "t", "schema_version": "", "payload": {}}}))

    def test_timestamp_shape(self):
        s = self.schema("job.schema.json")
        job = json.loads((ROOT / "conformance/fixtures/valid/job-accepted.json").read_text())
        self.assertEqual(V.validate(ROOT, s, job), [])
        self.assertTrue(V.validate(ROOT, s, dict(job, updated_at="2026-01-01")))


class Detects(unittest.TestCase):
    def copy(self):
        t = Path(tempfile.mkdtemp())
        for d in ("schemas", "conformance"):
            shutil.copytree(ROOT / d, t / d)
        self.addCleanup(shutil.rmtree, t)
        return t

    def test_a_wrong_expectation_fails(self):
        t = self.copy()
        m = json.loads((t / "conformance/manifest.json").read_text())
        m["fixtures"][0]["expect"] = "invalid"
        (t / "conformance/manifest.json").write_text(json.dumps(m))
        self.assertTrue(V.run(t)[1])

    def test_an_unlisted_fixture_fails(self):
        t = self.copy()
        (t / "conformance/fixtures/valid/extra.json").write_text("{}")
        self.assertTrue(any("not listed" in p for p in V.run(t)[1]))

    def test_a_lifecycle_expectation_that_does_not_hold_fails(self):
        t = self.copy()
        l = json.loads((t / "conformance/lifecycle.json").read_text())
        l["cases"][0]["accepted"] = False
        (t / "conformance/lifecycle.json").write_text(json.dumps(l))
        self.assertTrue(any("lifecycle" in p for p in V.run(t)[1]))


if __name__ == "__main__":
    unittest.main()
