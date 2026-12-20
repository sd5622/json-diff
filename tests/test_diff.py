import json
import tempfile
import unittest

import json_diff as jd


class TestDeepDiff(unittest.TestCase):
    def test_scalar_change(self):
        diffs = jd.deep_diff({"a": 1}, {"a": 2})
        self.assertEqual(diffs, ["$.a: 1 -> 2"])

    def test_nested_and_list(self):
        a = {"server": {"port": 80, "hosts": ["x", "y"]}}
        b = {"server": {"port": 8080, "hosts": ["x", "z"]}}
        diffs = jd.deep_diff(a, b)
        self.assertTrue(any("$.server.port: 80 -> 8080" == d for d in diffs))
        self.assertTrue(any("$.server.hosts[1]" in d for d in diffs))

    def test_identical(self):
        self.assertEqual(jd.deep_diff({"x": [1]}, {"x": [1]}), [])

    def test_file_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            old, new = f"{tmp}/a.json", f"{tmp}/b.json"
            for path, data in ((old, {"a": 1}), (new, {"a": 2})):
                with open(path, "w") as handle:
                    json.dump(data, handle)
            self.assertEqual(jd.main([old, new]), 0)


if __name__ == "__main__":
    unittest.main()
