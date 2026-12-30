"""JCP venue, archive and source selection without external requests."""
import json
import os
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

from test_sinum_library import invoke, review, script, study


class JcpTest(unittest.TestCase):
    def test_appendix_after_references(self):
        profile = script("math-literature-co-study", "quant_profile_corpus")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "extra.tex").write_text(r"\section{Extra tests}Area drift."
                                            r"\begin{figure}\caption{Error}\end{figure}")
            for bib in (r"\bibliography{refs}", r"\printbibliography[heading=bibintoc]",
                        r"\begin{thebibliography}{1}\bibitem{a}Reference.\end{thebibliography}"):
                (root / "main.tex").write_text(r"\documentclass{article}\begin{document}"
                                               r"\section{Introduction}Study." + bib +
                                               r"\appendix\input{extra}\end{document}")
                metrics, _, _ = profile.profile_tex_paper("P1", "Flow", 2026, "JCP", root)
                self.assertTrue(metrics["has_appendix"])
                self.assertEqual(metrics["figure_count"], 1)

    def test_journal_identity(self):
        for module, check in ((study, study.is_confirmed_journal_paper),
                              (review, review.is_confirmed_venue_paper)):
            pattern = re.compile(module.JOURNAL_PRESETS["jcp"]["match_regex"], re.I)
            for name in ("Journal of Computational Physics", "J. Comput. Phys. 544 (2026)",
                         "J Comput Phys", "J. Comp. Phys."):
                self.assertTrue(check({"journal_ref": name}, pattern))
                self.assertTrue(check({"comment": "Accepted in " + name,
                                       "doi": "10.1016/j.jcp.2025.114432"}, pattern))
                self.assertFalse(check({"comment": "Submitted to " + name}, pattern))
                self.assertFalse(check({"journal_ref": name, "doi": "10.1016/j.jcpx.2025.1"}, pattern))
            for doi in ("10.1006/jcph.1996.0130", "10.1016/0021-9991(81)90145-5"):
                self.assertTrue(check({"journal_ref": "J. Comput. Phys.", "doi": doi}, pattern))
            for other in ("JCP", "The Journal of Chemical Physics", "J. Chem. Phys.",
                          "Journal of Computational Physics: X", "J. Comput. Phys. X",
                          "Journal of Computational Physics Letters"):
                self.assertFalse(check({"journal_ref": other}, pattern), other)

    def test_separate_author_response(self):
        profile = script("math-literature-co-study", "quant_profile_corpus")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            preamble = r"\documentclass{elsarticle}\begin{document}"
            main = root / "main.tex"
            main.write_text(preamble + r"\input{results}\end{document}")
            (root / "results.tex").write_text(r"\section{Results}\begin{figure}"
                                              r"\caption{Mass drift}\end{figure}")
            (root / "response.tex").write_text(preamble + r"\section{Response}" +
                                               "Reply. " * 70 + r"\end{document}")
            (root / "notes.tex").write_text(preamble + r"\section{Notes}" +
                                            "Notes. " * 70 + r"\end{document}")
            for module in (study, profile, review):
                self.assertEqual(module.find_main_tex(root), main)
            self.assertEqual(review.extract_tex_structure(root)["fig_count"], 1)
            metrics, _, _ = profile.profile_tex_paper("P1", "Flow", 2026, "JCP", root)
            self.assertEqual(metrics["figure_count"], 1)

    def test_local_search_versions_and_revision_reuse(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            lib = root / "jcp"
            corpus = lib / "jcp-baseline-2024-2026/corpus"
            cohort = lib / "jcp-2024-2026-cohort"
            folder = corpus / "papers/P1"
            folder.mkdir(parents=True)
            (folder / "paper.pdf").write_bytes(b"%PDF")
            meta = dict(title="Interface transport", authors=["A"], journal_ref="J. Comput. Phys.",
                        doi="10.1016/j.jcp.2025.114432", published="2024", updated="2025",
                        arxiv_id="2401.00011v2", crossref_citations=29)
            meta["journal_ref"] += " 544 (2026), 114432, DOI " + meta["doi"]
            entry = dict(dir="papers/P1", meta=meta, arxiv_id=meta["arxiv_id"], pub_year=2026)
            (corpus / "manifest.json").write_text(json.dumps({"papers": [entry]}))
            for tag in ("v1", "vN"):
                tex = cohort / "papers/S8" / tag / "tex_src"
                tex.mkdir(parents=True)
                (tex / "main.tex").write_text(tag)
            diff = "papers/S8/revision_diff.md"
            (cohort / diff).write_text("S8")
            pair = dict(meta, id="S8", base_id="2401.00011", latest_id=meta["arxiv_id"],
                        v1_id="2401.00011v1", span_days=150, pub_year=2026, diff_file=diff)
            (cohort / "cohort_manifest.json").write_text(json.dumps({"papers": [pair]}))
            with patch.dict(os.environ, {name.upper() + "_LIBRARY": str(root / name)
                                         for name in study.LOCAL_JOURNALS}):
                query = ["--journal", "jcp", "--topic", "level set OR interface", "--json"]
                self.assertEqual(json.loads(invoke(study, *query, "--offline", "--years", "2025")), [])
                hits = json.loads(invoke(study, *query, "--max-results", "1", "--years", "2026"))
                self.assertEqual(hits, [dict(meta, pub_year=2026)])
                options = ["--journal", "jcp", "--offline", "--discover-only"]
                self.assertIn(meta["arxiv_id"], invoke(review, *options))
                self.assertIn(meta["doi"], invoke(review, *options))
                self.assertIn(meta["doi"], invoke(study, "--journal", "jcp", "--offline"))
                self.assertNotIn(meta["arxiv_id"], invoke(review, *options, "--min-span-days", "151"))
                with patch.object(study, "analyze_pdf", return_value={}):
                    invoke(study, "--offline", "--arxiv", "2401.00011", pair["v1_id"],
                           "--out", root / "bench")
                work = root / "bench/corpus"
                latest, initial = json.loads((work / "manifest.json").read_text())["papers"]
                self.assertEqual(latest["meta"]["doi"], meta["doi"])
                self.assertEqual((work / initial["dir"] / "tex_src/main.tex").read_text(), "v1")
                for module in (study, review):
                    with self.assertRaises(SystemExit):
                        invoke(module, "--journal", "jcp", "--offline", "--out", lib / "work",
                               *(["--download"] if module is study else []))


if __name__ == "__main__":
    unittest.main()
