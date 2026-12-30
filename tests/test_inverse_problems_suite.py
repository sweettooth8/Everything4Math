"""Exercise the IOP archive and manuscript formats without network or papers."""
import json
import os
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

from test_sinum_library import invoke, review, script, study


profile = script("math-literature-co-study", "quant_profile_corpus")


class InverseProblemsTest(unittest.TestCase):
    def test_venue_and_doi(self):
        for module, check in ((study, study.is_confirmed_journal_paper),
                              (review, review.is_confirmed_venue_paper)):
            match = re.compile(module.JOURNAL_PRESETS["ip"]["match_regex"], re.I)
            for name in ("Inverse Problems", "Inverse Problems 40 (2024)", "Inverse Probl. 42"):
                self.assertTrue(check({"journal_ref": name, "doi": "10.1088/1361-6420/ad2cf7"}, match))
                self.assertTrue(check({"comment": "Accepted for publication in " + name}, match))
                self.assertFalse(check({"comment": "Submitted to " + name}, match))
                self.assertFalse(check({"journal_ref": name, "doi": "10.3934/ipi.123"}, match))
            self.assertTrue(check({"journal_ref": "Inverse Problems 29",
                                   "doi": "https://doi.org/10.1088/0266-5611/29/4/045001"}, match))
            for other in ("Inverse Problems and Imaging", "Inverse Problems & Imaging",
                          "Inverse Problems in Science and Engineering", "Inverse Probl. Imaging",
                          "Journal of Inverse Problems", "IP"):
                self.assertFalse(check({"journal_ref": other}, match), other)
            self.assertFalse(check({"comment": "Published a paper on inverse problems"}, match))

    def test_recent_and_classic_manifests(self):
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp) / "ip"
            for year, collection, version in ((2013, "ip-classics", "1209.2736v3"),
                                              (2024, "ip-baseline-2024-2026", "2402.08844v2")):
                corpus = lib / collection / "corpus"
                folder = corpus / "papers/sample"
                folder.mkdir(parents=True)
                (folder / "paper.pdf").write_bytes(b"%PDF")
                meta = dict(title="Example", arxiv_title="Earlier title", authors=["A"], arxiv_id=version,
                            journal_ref="Inverse Problems", summary="Bayesian inference")
                record = dict(meta=meta, pub_year=year, dir="papers/sample", arxiv_id=version)
                (corpus / "manifest.json").write_text(json.dumps({"papers": [record]}))
            with patch.dict(os.environ, IP_LIBRARY=str(lib)):
                for name in ("ip", "inverse-problems"):
                    args = ("--journal", name, "--offline", "--json", "--topic", "Bayesian")
                    recent = json.loads(invoke(study, *args))
                    self.assertEqual(json.loads(invoke(study, *args[:-1], "Earlier title")), recent)
                    self.assertEqual([m["pub_year"] for m in recent], [2024])
                    older = json.loads(invoke(study, *args, "--years", "1985-2019"))
                    self.assertEqual([m["arxiv_id"] for m in older], ["1209.2736v3"])
                    self.assertEqual(json.loads(invoke(study, *args, "--years", "2025")), [])
                with self.assertRaises(SystemExit):
                    invoke(study, "--journal", "ip", "--offline", "--download", "--out", lib / "work")

    def test_local_pair_with_alias(self):
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp) / "ip"
            cohort = lib / "ip-2024-2026-cohort"
            for tag in ("v1", "vN"):
                folder = cohort / "papers/S4" / tag / "tex_src"
                folder.mkdir(parents=True)
                (folder / "main.tex").write_text(tag)
            diff = "papers/S4/revision_diff.md"
            (cohort / diff).write_text("sample")
            pair = dict(id="S4", title="Design", authors=["A"], journal_ref="Inverse Problems",
                        base_id="2406.05830", v1_id="2406.05830v1", latest_id="2406.05830v2",
                        published="2024", updated="2026", span_days=750, pub_year=2026, diff_file=diff)
            (cohort / "cohort_manifest.json").write_text(json.dumps({"papers": [pair]}))
            with patch.dict(os.environ, {key.upper() + "_LIBRARY": str(Path(tmp) / key)
                                         for key in study.LOCAL_JOURNALS}):
                for name in ("ip", "inverse-problems"):
                    result = invoke(review, "--journal", name, "--offline", "--discover-only")
                    self.assertIn(pair["latest_id"], result)
                invoke(study, "--offline", "--arxiv", pair["v1_id"], "--out", Path(tmp) / "work")
                work = Path(tmp) / "work/corpus"
                initial = json.loads((work / "manifest.json").read_text())["papers"][0]
                self.assertEqual((work / initial["dir"] / "tex_src/main.tex").read_text(), "v1")
                with self.assertRaises(SystemExit):
                    invoke(study, "--offline", "--arxiv", "2406.05830v3", "--out", Path(tmp) / "work")

    def test_split_pdf_headings_and_numbered_steps(self):
        with tempfile.TemporaryDirectory() as tmp:
            text = Path(tmp) / "text.txt"
            text.write_text("3\n\nUniversity of Example\n1\n\n\f1\n\nIntroduction\n"
                            "We give an example of sampling.\n2\n\n\f2\n2.1\n\nMethods\n"
                            "1. Initialize the method.\n2. Repeat until done.\n3\n\nConclusions\nEnd.")
            metrics, _, _ = profile.profile_pdf_text_paper("P3", "Sampling", 2024, "IP", text)
            self.assertEqual([x["title"] for x in metrics["section_outline"]],
                             ["Introduction", "Methods", "Conclusions"])
            self.assertGreater(metrics["intro_words"], 0)

    def test_preamble_end_macro(self):
        with tempfile.TemporaryDirectory() as tmp:
            main = Path(tmp) / "paper.tex"
            main.write_text(r"\documentclass{article}\def\ed{\end{document}}\begin{document}"
                            r"\section{Introduction}We study an inverse problem.\end{document}")
            metrics, _, _ = profile.profile_tex_paper("P29", "Cauchy", 2025, "IP", main)
            self.assertGreater(metrics["intro_words"], 0)


if __name__ == "__main__":
    unittest.main()
