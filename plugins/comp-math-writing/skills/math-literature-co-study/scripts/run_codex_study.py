#!/usr/bin/env python3
"""Run Codex (codex exec) as an independent analytical lens for comp-math-writing.

Modes:
  study  - Independently study a prepared authoritative literature corpus
           (TeX digests, PDF text, and rendered figure/table PNGs) across all
           5 computational-math writing & visualization dimensions, plus optional
           gap analysis against a user's draft manuscript.
  review - Act as an independent referee auditing a revised manuscript (and
           optional rendered figure PNGs) against a persisted style-dossier.md
           and plugin manuscript guardrails.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


def find_codex_binary() -> str | None:
    found = shutil.which("codex")
    if found:
        return found
    fallback = Path.home() / ".local" / "bin" / "codex"
    if fallback.exists() and os.access(fallback, os.X_OK):
        return str(fallback)
    return None


def collect_corpus_images(corpus_dir: Path, max_images: int) -> list[tuple[Path, str]]:
    """Round-robin rendered figure/table PNGs across papers in manifest.json."""
    manifest_path = corpus_dir / "manifest.json"
    if not manifest_path.exists() or max_images <= 0:
        return []
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception:
        return []

    per_paper: list[list[tuple[Path, str]]] = []
    for p in manifest.get("papers") or []:
        pid = p.get("id", "P?")
        title = ((p.get("meta") or {}).get("title") or pid)[:60]
        imgs = (p.get("pdf_stats") or {}).get("rendered_images") or []
        bucket: list[tuple[Path, str]] = []
        for rel in imgs:
            full = (corpus_dir / rel).resolve()
            if full.exists():
                bucket.append((full, f"{pid} ({title}) — `{rel}`"))
        if bucket:
            per_paper.append(bucket)

    selected: list[tuple[Path, str]] = []
    idx = 0
    while len(selected) < max_images:
        added = False
        for bucket in per_paper:
            if idx < len(bucket) and len(selected) < max_images:
                selected.append(bucket[idx])
                added = True
        if not added:
            break
        idx += 1
    return selected


def build_study_prompt(
    corpus_dir: Path,
    venue: str,
    manuscript: Path | None,
    images: list[tuple[Path, str]],
    focus: str,
) -> str:
    index_path = corpus_dir / "CORPUS_INDEX.md"
    index_text = (
        index_path.read_text(encoding="utf-8", errors="replace")[:14000]
        if index_path.exists()
        else "(CORPUS_INDEX.md not found; inspect manifest.json and papers/ directly.)"
    )

    quant_path = corpus_dir / "QUANT_PROFILE.md"
    quant_block = ""
    if quant_path.exists():
        quant_text = quant_path.read_text(encoding="utf-8", errors="replace")[:10000]
        quant_block = f"""
## Deterministic Quantitative Profile (`QUANT_PROFILE.md`)
{quant_text}
"""
    has_fig_inv = (corpus_dir / "fig_inventory.json").exists()
    fig_tax_instruction = (
        "3. **Visual Figure & Table Taxonomy Classification**: Inspect `fig_inventory.json` and every attached figure/table PNG. For every visually inspected figure, classify its primary type and subpanel types into the 7 canonical classes (`convergence`, `field_mesh`, `time_evolution`, `spectral_conditioning`, `cost_efficiency`, `statistical_ablation`, `schematic_diagram`, `other`) and every table into the 3 classes (`convergence_eoc`, `performance_cost`, `comparison_summary`, `other`). Include a compact **Visual Taxonomy Verification Table** (with `paper_id`, `fig_index`, `primary_class`, `subpanel_classes`, `has_slope_triangle`, `visual_notes`) and flag any heuristic misclassifications in `QUANT_PROFILE.md`.\n"
        if has_fig_inv or images
        else ""
    )

    img_block = (
        "\n".join(f"- Attached Image {i}: {label}" for i, (_, label) in enumerate(images, 1))
        if images
        else "- (No figure PNGs attached; rely on text/TeX excerpts.)"
    )

    manuscript_block = ""
    if manuscript is not None:
        manuscript_block = f"""
## Target User Manuscript to Cross-Audit
- Path: `{manuscript}`
- After studying the authoritative corpus, read this manuscript (and any local `\\input` TeX files it references) and add a dedicated **Section 6: Gap Analysis & Actionable Revision Plan for Target Manuscript** comparing the draft concretely against the corpus across every dimension.
"""

    focus_block = f"\n## Additional User Focus\n{focus.strip()}\n" if focus.strip() else ""

    return f"""You are a senior editor and referee in computational and applied mathematics serving as the **independent Codex analytical lens** in a joint AGY + Codex literature co-study.

## Mission
Study the prepared authoritative reference corpus in your current working directory (`{corpus_dir}`) for the target venue/subfield: **{venue}**.
Produce a deeply specific, evidence-backed Markdown report. Every non-trivial claim MUST cite concrete corpus evidence (e.g., `[P1 §2.1]`, `[P2 Thm 3.4]`, `[P3 Fig. 4]`, `[P2 Table 1]`). Avoid generic writing platitudes.

## Corpus Overview
{index_text}
{quant_block}
## Attached Rendered Figure / Table Pages (inspect visually!)
{img_block}
{manuscript_block}{focus_block}
## Inspection Protocol
1. Read `manifest.json` and each paper's `tex_excerpt.md` (when present) and key sections of `text.txt` (Abstract, Introduction, Theory/Proofs, Numerical Experiments, Tables/Captions, Conclusion).
2. Visually inspect every attached figure/table page PNG to extract concrete plotting and table aesthetics (panel geometry, font match, 4-sided spines vs. open axes, tick direction, color palette & colormaps, line/marker encoding, slope triangles, legends, 2D/3D shading, contour style, colorbar placement, table rules, significant digits).
{fig_tax_instruction}4. Respect our mandatory manuscript guardrails when translating observations into recommendations:
   - Never recommend putting software/solver product names (`MATLAB`, `Python`, `SciPy`, `ode15s`, etc.) in manuscript prose.
   - Never recommend explanatory `[...]` subtitles on theorem-like environments (only classical names or citations).
   - Keep figure/table captions to 1--2 lines (subject + panel mapping only).
   - Never add submission-portal boilerplate sections (`Data availability`, `Competing interests`, etc.).
   - If any reference arXiv preprint violates these guardrails, explicitly flag it under **Guardrail Conflict Flags** rather than imitating it.

## Required Markdown Output Structure
Write a clean, high-density Markdown report (~2,500--4,500 words; use compact tables and bullets without repeating material across sections) with these exact sections:

1. **Executive Profile & Quantitative Interpretation of the Target Venue / Subfield** (3--5 bullets synthesizing the defining qualitative craft AND quantitative structure/figure-mix signature of this corpus)
2. **Dimension 1: Structure & Narrative Style** (abstract length/pacing/6-move balance/symbol-number restraint, introduction word budget & architecture, section blueprint, transition craft, scholarly restraint)
3. **Dimension 2: Mathematical Theory & Derivation** (assumption placement & numbering, Lemma→Proposition→Theorem→Corollary→Remark choreography, inline vs. appendix proofs, constant tracking, proof modularity, notation standards)
4. **Dimension 3: Numerical Experiment Design & Organization** (mathematical discretization/algorithm reporting, verification → canonical → stress/edge → ablation/baseline ladder, explicit theory-to-experiment links, error/cost metrics)
5. **Dimension 4: Result Presentation, Tables, Plotting Style & Visual Taxonomy Verification** (table layout & numerical formatting, caption vs. body text division, exact visual figure grammar from attached PNGs & `.tex` markup, plus the **Visual Taxonomy Verification Table** auditing figure/subpanel classes)
6. **Dimension 5: Venue Conventions & Guardrail Conflict Flags** (LaTeX class/macro patterns, citation positioning, and any reference-paper habits we must NOT copy)
{("7. **Gap Analysis & Quantitative/Qualitative Revision Plan for Target Manuscript** (section-by-section, budget-deviation, and figure-mix deltas between the user's draft and the learned benchmark)" if manuscript is not None else "")}
{"8" if manuscript is not None else "7"}. **Top 5 Subtle Craft Insights** (non-obvious details that separate top-journal papers from average drafts)
"""


def build_review_prompt(
    dossier: Path,
    manuscript: Path,
    venue: str,
    images: list[tuple[Path, str]],
    focus: str,
) -> str:
    dossier_text = dossier.read_text(encoding="utf-8", errors="replace")[:20000]
    img_block = (
        "\n".join(f"- Attached Figure {i}: {label}" for i, (_, label) in enumerate(images, 1))
        if images
        else "- (No rendered manuscript figures attached.)"
    )
    focus_block = f"\n## Additional User Focus\n{focus.strip()}\n" if focus.strip() else ""

    return f"""You are an independent, rigorous anonymous referee for **{venue}** performing a post-revision verification pass.

## Target Revised Manuscript
- Path: `{manuscript}` (read this file and any local `\\input` sub-files it includes)

## Attached Rendered Manuscript Figures (if any)
{img_block}
{focus_block}
## Agreed Venue Style Dossier (`{dossier}`)
{dossier_text}

## Review Task
Audit the revised manuscript (and any attached figure images) strictly against BOTH the agreed Style Dossier above AND these hard guardrails:
1. Zero commercial software / programming language / built-in solver product names in manuscript prose.
2. Zero AI-style explanatory `[...]` subtitles on theorem/lemma/proposition/corollary/assumption environments (classical names or citations only).
3. Every figure and table caption is 1--2 lines (<= ~180 chars) stating only subject and subpanel mapping.
4. Zero submission-portal boilerplate sections (`Data availability`, `Competing interests`, `Conflict of interest`, `Ethical approval`, `CRediT`).
5. Abstract matches the target venue's length, clarity, notation/number restraint, and scholarly tone documented in the Style Dossier without hype.
6. Every theoretical claim is rigorously supported and explicitly linked to numerical benchmarks; every attached figure meets top-journal typography, spacing, legibility, and visual hierarchy standards.

## Required Markdown Output Structure
1. **Verdict Summary** (Submission-ready / Minor revisions / Substantive revisions, with 3-line rationale)
2. **Hard Guardrail Audit** (PASS/FAIL per rule, citing exact line numbers/matches for any violation)
3. **Must-Fix Issues** (exact section/line/figure reference + concrete replacement/fix)
4. **High-Leverage Polish Suggestions** (narrative, theorem/proof flow, experiment rigor, table/figure refinement backed by the Style Dossier)
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Invoke Codex CLI in read-only mode for joint literature study or post-revision review.")
    ap.add_argument("--mode", choices=["study", "review"], default="study", help="Execution mode (default: study)")
    ap.add_argument("--corpus", help="Prepared corpus directory (required for --mode study)")
    ap.add_argument("--dossier", help="Persisted style-dossier.md path (required for --mode review)")
    ap.add_argument("--manuscript", help="Path to user's LaTeX manuscript (optional in study, required in review)")
    ap.add_argument("--venue", default="Top Computational Mathematics Journal (SINUM / SISC / Inverse Problems)", help="Target journal and subfield")
    ap.add_argument("--focus", default="", help="Optional extra analytical focus")
    ap.add_argument("--images", nargs="*", default=[], help="Explicit PNG/JPG paths to attach via -i (overrides corpus auto-selection if provided)")
    ap.add_argument("--max-images", type=int, default=8, help="Max auto-selected corpus figure PNGs (default: 8)")
    ap.add_argument("--out", required=True, help="Output Markdown report path")
    ap.add_argument("--model", default="", help="Optional Codex model override (defaults to Codex CLI default)")
    ap.add_argument("--effort", choices=["low", "medium", "high"], default="high", help="Codex reasoning effort (default: high)")
    ap.add_argument("--web-search", choices=["disabled", "cached", "indexed", "live"], default="disabled", help="Codex web search mode (default: disabled)")
    ap.add_argument("--timeout", type=int, default=900, help="Subprocess timeout in seconds (default: 900)")
    ap.add_argument("--dry-run", action="store_true", help="Print resolved command and prompt without executing Codex")
    args = ap.parse_args()

    out_path = Path(args.out).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    log_path = out_path.with_suffix(out_path.suffix + ".log")
    meta_path = out_path.with_suffix(out_path.suffix + ".meta.json")

    manuscript_path = Path(args.manuscript).expanduser().resolve() if args.manuscript else None
    if manuscript_path is not None and not manuscript_path.exists():
        print(f"[error] Manuscript path not found: {manuscript_path}", file=sys.stderr)
        return 2

    explicit_images: list[tuple[Path, str]] = []
    for im in args.images:
        ip = Path(im).expanduser().resolve()
        if ip.exists():
            explicit_images.append((ip, ip.name))
        else:
            print(f"[warn] Skipping missing image: {ip}", file=sys.stderr)

    if args.mode == "study":
        if not args.corpus:
            ap.error("--corpus is required for --mode study")
        corpus_dir = Path(args.corpus).expanduser().resolve()
        if not corpus_dir.is_dir():
            print(f"[error] Corpus directory not found: {corpus_dir}", file=sys.stderr)
            return 2
        images = explicit_images if explicit_images else collect_corpus_images(corpus_dir, args.max_images)
        workdir = corpus_dir
        prompt = build_study_prompt(corpus_dir, args.venue, manuscript_path, images, args.focus)
    else:
        if not args.dossier or not manuscript_path:
            ap.error("--dossier and --manuscript are required for --mode review")
        dossier_path = Path(args.dossier).expanduser().resolve()
        if not dossier_path.exists():
            print(f"[error] Dossier not found: {dossier_path}", file=sys.stderr)
            return 2
        images = explicit_images
        workdir = manuscript_path.parent if manuscript_path.is_file() else manuscript_path
        prompt = build_review_prompt(dossier_path, manuscript_path, args.venue, images, args.focus)

    codex_bin = find_codex_binary()
    if not codex_bin and not args.dry_run:
        print("[error] `codex` CLI binary not found in PATH or ~/.local/bin/codex.", file=sys.stderr)
        return 2

    cmd: list[str] = [
        codex_bin or "codex",
        "exec",
        "-c",
        'approval_policy="never"',
        "--ephemeral",
        "--skip-git-repo-check",
        "--ignore-user-config",
        "--no-read-memories",
        "--no-subagents",
        "-s",
        "read-only",
        "--effort",
        args.effort,
        "--web-search",
        args.web_search,
        "-C",
        str(workdir),
        "-o",
        str(out_path),
    ]
    if args.model:
        cmd.extend(["-m", args.model])
    for img_path, _ in images:
        cmd.extend(["-i", str(img_path)])
    cmd.append("-")

    if args.dry_run:
        print("=== DRY RUN COMMAND ===")
        print(" ".join(cmd))
        print("\n=== ATTACHED IMAGES ===")
        for i, (ip, lbl) in enumerate(images, 1):
            print(f"{i}. {ip} ({lbl})")
        print("\n=== PROMPT ===")
        print(prompt)
        return 0

    t0 = time.monotonic()
    try:
        with open(log_path, "w", encoding="utf-8") as lf:
            proc = subprocess.run(
                cmd,
                input=prompt,
                text=True,
                stdout=lf,
                stderr=subprocess.STDOUT,
                timeout=args.timeout,
            )
        duration = round(time.monotonic() - t0, 2)
        returncode = proc.returncode
    except subprocess.TimeoutExpired:
        duration = round(time.monotonic() - t0, 2)
        with open(log_path, "a", encoding="utf-8") as lf:
            lf.write(f"\n[TIMEOUT after {args.timeout}s]\n")
        meta = {
            "mode": args.mode,
            "venue": args.venue,
            "workdir": str(workdir),
            "attached_images": [str(p) for p, _ in images],
            "exit_code": 124,
            "timed_out": True,
            "duration_sec": duration,
            "log_file": str(log_path),
        }
        meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[error] Codex timed out after {args.timeout}s. Log: {log_path}", file=sys.stderr)
        return 124

    ok = returncode == 0 and out_path.exists() and out_path.stat().st_size > 0
    meta = {
        "mode": args.mode,
        "venue": args.venue,
        "workdir": str(workdir),
        "effort": args.effort,
        "web_search": args.web_search,
        "model_override": args.model or None,
        "attached_images": [str(p) for p, _ in images],
        "exit_code": returncode,
        "timed_out": False,
        "duration_sec": duration,
        "output_file": str(out_path),
        "output_bytes": out_path.stat().st_size if out_path.exists() else 0,
        "log_file": str(log_path),
    }
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if not ok:
        print(f"[error] Codex exec failed (exit={returncode}, duration={duration}s). See {log_path}", file=sys.stderr)
        tail = "\n".join(log_path.read_text(encoding="utf-8", errors="replace").splitlines()[-35:])
        print(tail, file=sys.stderr)
        return returncode or 1

    print(
        f"Codex {args.mode} completed in {duration}s "
        f"({meta['output_bytes']} bytes, {len(images)} image(s) attached)."
    )
    print(f"Report: {out_path}")
    print(f"Log:    {log_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
