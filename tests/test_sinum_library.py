"""Offline regression tests using a miniature library, without private papers."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


def script(skill, name):
    skills = Path(__file__).resolve().parents[1] / "plugins/comp-math-writing/skills"
    spec = importlib.util.spec_from_file_location(name, skills / skill / "scripts" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


study = script("math-literature-co-study", "prepare_corpus")
review = script("journal-referee-distiller", "mine_arxiv_revisions")


def invoke(module, *args):
    stdout = io.StringIO()
    with patch.object(sys, "argv", [module.__file__, *map(str, args)]), \
            contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(io.StringIO()), \
            patch.object(module, "http_get", side_effect=AssertionError("unexpected HTTP")) as http:
        try:
            module.main()
        finally:
            http.assert_not_called()
    return stdout.getvalue()


class StatementTest(unittest.TestCase):
    def test_disabled_draft_content_is_excluded(self):
        profile = script("math-literature-co-study", "quant_profile_corpus")
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp)
            (src / "main.tex").write_text(r"""
                \documentclass{article}
                \begin{document}
                \section{Introduction}With 5\% error.
                % \begin{comment}
                \begin{table}\caption{Published results}\end{table}
                \begin{comment}
                \begin{table}\caption{Obsolete results}\end{table}
                \end{comment}
                \iffalse \begin{figure}\caption{Draft}\end{figure} \fi
                \end{document}
            """)
            digest = study.analyze_tex(src, src / "excerpt.md")
            metrics, _, tables = profile.profile_tex_paper("P1", "Sample", 2026, "SINUM", src)
            for result in (digest, metrics):
                self.assertEqual(result["table_count"], 1)
                self.assertEqual(result["figure_count"], 0)
            self.assertEqual(tables[0]["caption"], "Published results")

    def test_restatable_theorems_counted_once_in_digest_and_profile(self):
        profile = script("math-literature-co-study", "quant_profile_corpus")
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp)
            (src / "main.tex").write_text(r"""
                \documentclass{article}
                \begin{document}
                \section{Introduction}
                \begin{restatable}[Stability]{theorem}{stable}A bound.\end{restatable}
                \section{Analysis}
                \begin{restatable*}{proposition}{estimate}A step.\end{restatable*}
                \stable* \estimate*
                \end{document}
            """)
            digest = study.analyze_tex(src, src / "excerpt.md")
            metrics, _, _ = profile.profile_tex_paper("P1", "Sample", 2024, "SINUM", src)
            for result in (digest, metrics):
                self.assertEqual(result["theorem_total"], 2)
                self.assertEqual(result["theorem_counts"]["theorem"], 1)
                self.assertEqual(result["theorem_counts"]["proposition"], 1)
                self.assertEqual(result["theorem_opt_titles"], 1)
            self.assertTrue(metrics["main_theorem_in_intro"])


class LibraryTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "output"
        self.lib = Path(tmp.name) / "library"
        env = patch.dict(os.environ, SINUM_LIBRARY=str(self.lib))
        env.start()
        self.addCleanup(env.stop)
        self.meta = dict(arxiv_id="2401.00001v2", title="Sample", summary="Finite element",
                         authors=["A"], journal_ref="SIAM J. Numer. Anal.", pub_year=2025)
        corpus = self.lib / "sinum-baseline-2024-2026/corpus"
        paper = corpus / "papers/P7_2401.00001v2"
        paper.mkdir(parents=True)
        (paper / "paper.pdf").write_bytes(b"%PDF")
        record = dict(arxiv_id=self.meta["arxiv_id"], pub_year=2025, meta=self.meta,
                      dir=str(paper.relative_to(corpus)))
        (corpus / "manifest.json").write_text(json.dumps({"papers": [record]}))
        cohort = self.lib / "sinum-2024-2026-cohort"
        pair = cohort / "papers/S8_2401.00002"
        for version in ("v1", "vN"):
            src = pair / version / "tex_src"
            src.mkdir(parents=True)
            (src / "main.tex").write_text(version)
        (pair / "revision_diff.md").write_text("S8")
        rec = dict(self.meta, id="S8", base_id="2401.00002", v1_id="2401.00002v1",
                   latest_id="2401.00002v3", published="2024", updated="2025", span_days=365,
                   diff_file="papers/S8_2401.00002/revision_diff.md", revision_class="SUBSTANTIVE_REVISION",
                   signal_score=10, word_delta=1, math_added=1, math_removed=0, math_modified=0,
                   fig_delta=0, tab_delta=0, cites_added=0)
        (cohort / "cohort_manifest.json").write_text(json.dumps({"papers": [rec]}))

    def test_local_search_and_year_filter(self):
        result = invoke(study, "--journal", "sinum", "--topic", "other OR finite ELEMENT",
                        "--max-results", 1, "--json")
        self.assertEqual(json.loads(result), [self.meta])
        result = invoke(study, "--journal", "sinum", "--years", 2024, "--offline", "--json")
        self.assertEqual(json.loads(result), [])

    def test_supplement_deduplicates_versions(self):
        remote = [dict(self.meta, arxiv_id=aid) for aid in ("2401.00001v3", "2401.00003v1")]
        with patch.object(study, "discover_verified_journal_papers", return_value=remote):
            result = invoke(study, "--journal", "sinum", "--json", "--max-results", 2)
            self.assertEqual(json.loads(result), [self.meta, remote[1]])

    def test_explicit_versions_and_pdf_only(self):
        with patch.object(study, "analyze_pdf", return_value={}), patch.object(study, "analyze_tex", return_value={}):
            invoke(study, "--arxiv", "2401.00001", "2401.00001v2", "2401.00002v1", "2401.00002",
                   "--out", self.out, "--offline")
        corpus = self.out / "corpus"
        records = json.loads((corpus / "manifest.json").read_text())["papers"]
        self.assertEqual([p["arxiv_id"] for p in records], ["2401.00001v2", "2401.00002v1", "2401.00002v3"])
        self.assertTrue((corpus / records[0]["dir"] / "paper.pdf").exists())
        for rec, version in zip(records[1:], ("v1", "vN")):
            self.assertEqual((corpus / rec["dir"] / "tex_src/main.tex").read_text(), version)

    def test_offline_miss_and_write_protection(self):
        with self.assertRaises(SystemExit):
            invoke(study, "--offline", "--arxiv", "2401.00001v3", "--out", self.out)
        with self.assertRaises(SystemExit):
            invoke(review, "--offline", "--arxiv-ids", "2401.00001", "--out", self.out)
        for module in (study, review):
            with self.assertRaises(SystemExit):
                invoke(module, "--offline", "--journal", "sinum", "--out", self.lib,
                       *(["--download"] if module is study else []))

    def test_reuse_diff_preserves_original_identifier(self):
        invoke(review, "--journal", "sinum", "--max-papers", 1, "--out", self.out)
        rec = json.loads((self.out / "cohort_manifest.json").read_text())["papers"][0]
        self.assertEqual(rec["id"], "S8")
        self.assertEqual((self.out / rec["diff_file"]).read_text(), "S8")


if __name__ == "__main__":
    unittest.main()
