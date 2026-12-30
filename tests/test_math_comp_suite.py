"""Verify Math. Comp. discovery and reuse with an isolated, offline archive."""
import json
import os
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

from test_sinum_library import invoke, review, script, study


class MathCompTest(unittest.TestCase):
    def test_chapter_with_commented_preamble(self):
        profile = script("math-literature-co-study", "quant_profile_corpus")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            main = root / "master.tex"
            main.write_text(r"\documentclass{amsart}\begin{document}"
                            r"\input{intro}\input{proof}\end{document}")
            (root / "intro.tex").write_text(r"\section{Introduction}We prove an error bound.")
            (root / "proof.tex").write_text(
                "%\\documentclass{article}\n%\\begin{document}\n"
                r"\section{Proof}" + "A longer chapter. " * 20)
            for module in (study, review, profile):
                self.assertEqual(module.find_main_tex(root), main)
            metrics, _, _ = profile.profile_tex_paper("P1", "Sample", 2026, "Math. Comp.", root)
            self.assertGreater(metrics["intro_words"], 0)

    def test_venue_evidence(self):
        for module, check in ((study, study.is_confirmed_journal_paper),
                              (review, review.is_confirmed_venue_paper)):
            match = re.compile(module.JOURNAL_PRESETS["mcomp"]["match_regex"], re.I)
            for name in ("Mathematics of Computation", "Math. Comp. 95 (2026)", "Math Comp"):
                self.assertTrue(check({"journal_ref": name}, match))
                self.assertTrue(check({"comment": "Accepted for publication in " + name}, match))
                self.assertFalse(check({"comment": "Submitted to " + name}, match))
            for name in ("Applied Math. Comp.", "Appl. Math. Comp.", "Math. Comp. Simul.",
                         "Math. Comp. Modelling", "Math. Comput. Sci.", "Math. Comp. Sci."):
                self.assertFalse(check({"journal_ref": name}, match), name)

    def test_match_by_issue_year_and_reuse_by_exact_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            lib = root / "mcomp"
            corpus = lib / "mcomp-baseline-2024-2026/corpus"
            pair = lib / "mcomp-2024-2026-cohort"
            paper = corpus / "papers/P1"
            paper.mkdir(parents=True)
            (paper / "paper.pdf").write_bytes(b"%PDF")
            meta = dict(arxiv_id="2401.00011v2", journal_ref="Math. Comp. 95 (2026)",
                        title="Splitting", authors=["A"], published="2024", updated="2025")
            rec = dict(meta=meta, dir="papers/P1", pub_year=2026, arxiv_id=meta["arxiv_id"])
            (corpus / "manifest.json").write_text(json.dumps({"papers": [rec]}))
            for tag in ("v1", "vN"):
                tex = pair / "papers/S8" / tag / "tex_src"
                tex.mkdir(parents=True)
                (tex / "main.tex").write_text(tag)
            diff = "papers/S8/revision_diff.md"
            (pair / diff).write_text("S8")
            rec = dict(meta, id="S8", base_id="2401.00011", v1_id="2401.00011v1",
                       latest_id=meta["arxiv_id"], journal_ref="Math. Comp. (2025)",
                       pub_year=2025, span_days=180, diff_file=diff)
            (pair / "cohort_manifest.json").write_text(json.dumps({"papers": [rec]}))

            with patch.dict(os.environ, MCOMP_LIBRARY=str(lib), SINUM_LIBRARY=str(root / "sinum"),
                            SIAP_LIBRARY=str(root / "siap")):
                for name in ("mcomp", "math-comp"):
                    query = ["--journal", name, "--topic", "splitting", "--json", "--offline"]
                    self.assertEqual(json.loads(invoke(study, *query, "--years", "2025")), [])
                    self.assertEqual(json.loads(invoke(study, *query, "--years", "2026")),
                                     [dict(meta, pub_year=2026)])
                    pairs = invoke(review, "--journal", name, "--years", "2025-2025",
                                   "--offline", "--discover-only")
                    self.assertIn(meta["arxiv_id"], pairs)
                self.assertEqual(json.loads(invoke(study, "--journal", "siap", "--offline", "--json")), [])
                with patch.object(study, "analyze_pdf", return_value={}):
                    invoke(study, "--offline", "--arxiv", "2401.00011", "2401.00011v1",
                           "--out", root / "work")
                work = root / "work/corpus"
                latest, first = json.loads((work / "manifest.json").read_text())["papers"]
                self.assertEqual(latest["pub_year"], 2026)
                self.assertTrue((work / latest["dir"] / "paper.pdf").exists())
                self.assertEqual((work / first["dir"] / "tex_src/main.tex").read_text(), "v1")
                with self.assertRaises(SystemExit):
                    invoke(study, "--offline", "--arxiv", "2401.00011v3", "--out", root / "work")
                with self.assertRaises(SystemExit):
                    invoke(review, "--journal", "math-comp", "--offline", "--out", lib / "scratch")


if __name__ == "__main__":
    unittest.main()
