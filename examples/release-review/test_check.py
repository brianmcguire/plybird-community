import contextlib
import io
import json
import unittest

import check


class ReleaseReviewTests(unittest.TestCase):
    def setUp(self):
        self.policy, self.cases = check.read_inputs()
        self.correct = {row["id"]: row["expected"] for row in self.cases}

    def test_training_and_tests_do_not_overlap(self):
        rows = (check.HERE / "practice.jsonl").read_text(encoding="utf-8").splitlines()
        practice = [json.loads(line) for line in rows]
        self.assertGreaterEqual(len({row["prompt"] for row in practice}), 4)
        self.assertEqual({row["answer"] for row in practice}, {"READY", "HOLD"})
        self.assertTrue({row["prompt"] for row in practice}.isdisjoint(
            row["prompt"] for row in self.cases))

    def test_prompt_export_excludes_answer_key(self):
        rows = list(check.prompts(self.policy, self.cases))
        self.assertEqual(len(rows), 6)
        for row, source in zip(rows, self.cases):
            self.assertEqual(row, {"id": source["id"], "prompt": self.policy + "\n\n" + source["prompt"]})

    def test_scores_and_output_privacy(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(check.score(self.cases, self.correct), 6)
            self.assertEqual(check.score(self.cases, dict(self.correct, A="READY")), 5)
            self.assertEqual(check.score(self.cases, dict(self.correct, A="some extra text")), 5)
        self.assertNotIn("some extra text", buf.getvalue())

    def test_incomplete_or_duplicate_answers(self):
        for invalid in [{}, [], dict(self.correct, extra="HOLD"), dict(self.correct, A="")]:
            with self.assertRaises(ValueError):
                check.score(self.cases, invalid)
        with self.assertRaises(ValueError):
            json.loads('{"A":"HOLD","A":"READY"}', object_pairs_hook=check.unique_keys)


if __name__ == "__main__":
    unittest.main()
