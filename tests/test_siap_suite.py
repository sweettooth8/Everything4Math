"""Exercise SIAP without requiring a private archive or network connection."""
import json
import os
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

from test_sinum_library import invoke, review, script, study


profile = script("math-literature-co-study", "quant_profile_corpus")
skills = Path(__file__).resolve().parents[1] / "plugins/comp-math-writing/skills"
baseline = skills / "siap-study/references/siap-baseline-2024-2026.json"


class SiapTest(unittest.TestCase):
    def test_venue_evidence(self):
        for module, check in ((study, study.is_confirmed_journal_paper),
                              (review, review.is_confirmed_venue_paper)):
            match = re.compile(module.JOURNAL_PRESETS["siap"]["match_regex"], re.I)
            for venue in ("SIAM Journal on Applied Mathematics", "SIAM J. Appl. Math.", "SIAP"):
                self.assertTrue(check({"journal_ref": venue}, match))
                self.assertTrue(check({"comment": "Accepted for publication in " + venue}, match))
                self.assertFalse(check({"comment": "Submitted to " + venue}, match))
            for venue in ("SIAM Journal on Applied Dynamical Systems", "SIAM J. Appl. Algebra Geom.",
                          "SIAM J. Math. Anal.", "SINUM"):
                self.assertFalse(check({"journal_ref": venue}, match))

    def test_library_selection_and_revision_span(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            corpus = root / "siap-baseline-2024-2026/corpus"
            pair = root / "siap-2024-2026-cohort"
            aid = "2401.00003v2"
            meta = dict(arxiv_id=aid, pub_year=2025, journal_ref="SIAM J. Appl. Math.",
                        title="Waves", authors=["A"], published="2024-01-01", updated="2024-02-06")
            paper = corpus / "papers/P1"
            paper.mkdir(parents=True)
            (paper / "paper.pdf").write_bytes(b"%PDF")
            rec = dict(meta=meta, dir="papers/P1", pub_year=2025, arxiv_id=aid)
            (corpus / "manifest.json").write_text(json.dumps({"papers": [rec]}))
            for tag in ("v1", "vN"):
                tex = pair / "papers/S7" / tag / "tex_src"
                tex.mkdir(parents=True)
                (tex / "main.tex").write_text(tag)
            diff = "papers/S7/revision_diff.md"
            (pair / diff).write_text("S7")
            rec = dict(meta, id="S7", base_id=aid[:-2], v1_id=aid[:-1]+"1", latest_id=aid,
                       diff_file=diff, span_days=36)
            (pair / "cohort_manifest.json").write_text(json.dumps({"papers": [rec]}))
            with patch.dict(os.environ, SIAP_LIBRARY=tmp, SINUM_LIBRARY=str(root / "absent")):
                result = invoke(study, "--journal", "siap", "--topic", "waves", "--json", "--offline")
                self.assertEqual(json.loads(result), [meta])
                self.assertEqual(json.loads(invoke(study, "--journal", "sinum", "--json", "--offline")), [])
                query = ["--journal", "siap", "--offline", "--discover-only"]
                self.assertIn(aid, invoke(review, *query))
                self.assertNotIn(aid, invoke(review, *query, "--min-span-days", 60))
                with tempfile.TemporaryDirectory() as work, patch.object(study, "analyze_pdf", return_value={}):
                    invoke(study, "--arxiv", aid[:-2], "--offline", "--out", work)
                    result = json.loads((Path(work) / "corpus/manifest.json").read_text())
                    self.assertEqual(result["papers"][0]["arxiv_id"], aid)
                with self.assertRaises(SystemExit):
                    invoke(study, "--journal", "sinum", "--offline", "--local", paper, "--download", "--out", root)

    def test_annotated_counts_and_figure_free_draft(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "tex_src"
            src.mkdir()
            plain = r"\documentclass{article}\begin{document}\section{Introduction}A model."
            (src / "main.tex").write_text(plain + r"\begin{figure}\caption{A regime.}\end{figure}\end{document}")
            draft = root / "draft.tex"
            draft.write_text(plain + r"\end{document}")
            metrics, figs, tabs = profile.profile_tex_paper("P1", "Sample", 2024, "SIAP", src)
            ann = root / "annotations.json"
            ann.write_text(json.dumps({"figures": [dict(paper_id="P1", fig_index=1,
                primary_class="field_mesh", subpanel_classes=["field_mesh", "field_mesh"])]}))
            self.assertEqual(profile.apply_annotations(figs, tabs, ann), 1)
            profile.update_panel_counts([metrics], figs)
            agg = profile.aggregate_corpus([metrics], figs, tabs)
            self.assertEqual(agg["total_subpanels"], 2)
            self.assertEqual(metrics["total_subpanels"], 2)
            self.assertEqual(metrics["multi_panel_figure_count"], 1)
            self.assertEqual(agg["distributions"]["avg_subpanels_per_figure"]["median"], 2)
            target, _, _ = profile.profile_tex_paper("DRAFT", "Draft", None, "", draft)
            report = profile.render_quant_markdown("SIAP", agg, [metrics], baseline=json.loads(baseline.read_text()),
                                                   target_metrics=target)
            audit = report.split("Target Manuscript Quantitative Deviation Audit")[-1]
            for key in ("Subpanels / Figure", "Caption Mean Words"):
                row = next(line for line in audit.splitlines() if key in line)
                self.assertIn("N/A", row)


if __name__ == "__main__":
    unittest.main()
