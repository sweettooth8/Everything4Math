#!/usr/bin/env python3
"""Run Codex (codex exec) in strict read-only mode for:
  1. --mode distill : Forensic reverse-engineering of hidden referee criteria from
                      a mined arXiv v1 -> vN revision cohort.
  2. --mode referee : Independent Referee #2 audit of a user's manuscript using a
                      distilled <journal>-referee skill and evidence dossier.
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


def find_codex_binary() -> str | None:
    found = shutil.which("codex")
    if found:
        return found
    fallback = Path.home() / ".local" / "bin" / "codex"
    if fallback.exists() and os.access(fallback, os.X_OK):
        return str(fallback)
    return None


def build_distill_prompt(cohort_dir: Path, journal: str, years: str, focus: str) -> str:
    index_path = cohort_dir / "COHORT_INDEX.md"
    index_text = (
        index_path.read_text(encoding="utf-8", errors="replace")[:18000]
        if index_path.exists()
        else "(COHORT_INDEX.md missing; inspect cohort_manifest.json and papers/*/revision_diff.md directly.)"
    )
    focus_block = f"\n## Additional User Focus\n{focus.strip()}\n" if focus.strip() else ""

    return f"""You are a senior Associate Editor and veteran referee for **{journal}**, serving as the **independent Codex forensic lens** in a joint AGY + Codex distillation of a journal referee expert skill.

## Mission
Analyze the mined multi-version arXiv revision cohort (`v1` submission → `vN` accepted/published version) in your working directory (`{cohort_dir}`) covering **{journal} ({years})**.
Because {journal} uses closed peer review, your job is to **forensically reverse-engineer the hidden referee criteria, hard acceptance bars (硬指标), and recurring landmines (雷区)** directly from the observed `v1 → vN` diffs.

## Cohort Overview
{index_text}
{focus_block}
## Forensic Inspection Protocol
1. Read `cohort_manifest.json` and EVERY `SUBSTANTIVE_REVISION` paper's `papers/*/revision_diff.md` (and check `MINOR_REVISION` papers if relevant; ignore `COSMETIC_ONLY` banner updates).
2. Where a crucial hypothesis change, newly added lemma/remark, or numerical stress test needs fuller context, inspect the underlying `papers/*/v1/tex_src` and `papers/*/vN/tex_src` excerpts directly.
3. **Separate referee-driven signals from author copy-editing**: Focus on substantive changes—exposed/relaxed/tightened assumptions, parameter-independent constant proofs, newly added technical lemmas/remarks/appendices, discrete well-posedness proofs, upgraded numerical stress regimes/tables/baselines, toned-down claims in Abstract/Intro, explicit limitations, and newly added citations.
4. **Evidence discipline**: Every single rule, hard bar, or landmine MUST cite concrete cohort IDs (`[S1]`, `[S3]`, `[S7]`) and summarize the exact observed `v1 → vN` edit. Never invent referee quotes or emit generic writing platitudes unsupported by the cohort.

## Required Markdown Output Structure (~2,800--4,800 words; dense, high-signal tables & bullets)
1. **Cohort Forensic Summary**: Quantitative synthesis of how accepted {journal} papers evolved from `v1` to `vN` (median revision span, word/math/figure/citation expansion patterns, dominant revision drivers).
2. **Hard Acceptance Bars (硬指标 — Non-Negotiable for {journal})**: 6--8 concrete, empirically observed bars ranked by cohort prevalence (`Core Pattern >=3 papers`, `Recurring Signal 2 papers`, `High-Severity Single Case`), each with exact `[Sk]` `v1 → vN` evidence and operational verification questions.
3. **Recurring Referee Landmines (高频雷区 — Major Revision & Rejection Triggers)**: Concrete failure modes seen in `v1` drafts that referees forced authors to fix, retract, or tone down, tagged with severity (`Reject / Desk-Reject`, `Major Revision`, `Minor Revision`) and `[Sk]` evidence.
4. **Deep Taxonomy Breakdown (7 Categories)**:
   - A. Hypotheses, Regularity & Parameter-Independent Constants
   - B. Proof Rigor, Auxiliary Lemmas & Sharpness/Lower Bounds
   - C. Discrete Scheme Well-Posedness & Algorithmic Precision
   - D. Numerical Verification, Stress Tests & Baselines
   - E. Claim Calibration, Scope & Limitations
   - F. Literature Positioning & Requested Citations
   - G. Structural Choreography & Presentation Craft
5. **Distilled {journal} Referee Audit Checklist & Decision Matrix**: Concrete operational criteria distinguishing `Accept`, `Minor Revision`, `Major Revision`, and `Reject` that can be directly embedded into a `{journal}` referee skill.
6. **Top 5 Subtle {journal}-Specific Referee Instincts**: Non-obvious patterns that distinguish a genuine {journal} referee from a generic math reviewer.
"""


def build_referee_prompt(
    referee_skill: Path,
    evidence_file: Path | None,
    manuscript: Path,
    journal: str,
    images: list[Path],
    focus: str,
) -> str:
    skill_text = referee_skill.read_text(encoding="utf-8", errors="replace")[:18000]
    ev_note = (
        f"- Empirical evidence dossier available on disk at: `{evidence_file}` (consult for concrete precedents if helpful)."
        if evidence_file and evidence_file.exists()
        else ""
    )
    img_block = (
        "\n".join(f"- Attached Manuscript Figure {i}: `{im.name}`" for i, im in enumerate(images, 1))
        if images
        else "- (No rendered manuscript figures attached.)"
    )
    focus_block = f"\n## Additional Review Focus Requested by Author\n{focus.strip()}\n" if focus.strip() else ""

    return f"""You are **Referee #2**, an independent, rigorous senior referee for **{journal}**.

## Your Calibrated Journal Referee Persona (`{referee_skill}`)
{skill_text}
{ev_note}

## Manuscript Under Review
- Path: `{manuscript}` (read this file completely, plus any local `\\input` / `\\include` `.tex` files it loads)

## Attached Rendered Figures
{img_block}
{focus_block}
## Refereeing Mandate
1. Perform a thorough, honest, mathematically rigorous peer review strictly calibrated to **{journal}**'s empirical hard bars and landmines above. Do NOT flatter the author or gloss over proof gaps, hidden constant dependencies, weak numerical verification, or overclaims.
2. Cite exact locations in the manuscript (`Section X.Y`, `Theorem X.Y`, `Lemma X.Y`, `Eq. (X)`, `Line N`, `Figure X`, `Table X`) for every single critique.
3. For every major or minor issue, propose a **concrete mathematical, algorithmic, experimental, or structural remedy** (not vague complaints).
4. Also audit manuscript hygiene against `comp-math-writing` guardrails (no software/solver product names in prose, no AI-style `[...]` theorem subtitles, 1--2 line captions, no submission-portal boilerplate, 6-move abstract discipline).

## Required Referee #2 Report Format (~1,800--3,200 words)
1. **Recommendation**: One of `Accept`, `Minor Revision`, `Major Revision`, `Reject` + 1-paragraph executive rationale.
2. **Summary of Contribution & Fit for {journal}**: Brief neutral technical summary + fit/significance assessment.
3. **Hard-Bar Scorecard**: Compact table rating the manuscript (`PASS` / `PARTIAL` / `FAIL`) against each distilled {journal} Hard Bar with exact manuscript citations.
4. **Major Comments (Must Resolve Before Acceptance)**: Numbered, rigorous, location-cited mathematical/experimental/scope issues + concrete fixes.
5. **Minor Comments & Presentation/Hygiene Audit**: Numbered minor technical, notation, figure/table, caption, and guardrail issues.
6. **Direct Questions for the Authors**: 3--5 pointed referee questions the authors must answer in a revision response letter.
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Run Codex in read-only mode for journal referee distillation or independent Referee #2 review.")
    ap.add_argument("--mode", choices=["distill", "referee"], required=True, help="Execution mode")
    ap.add_argument("--journal", default="SIAM Journal on Numerical Analysis (SINUM)", help="Target journal name")
    ap.add_argument("--years", default="2024-2026", help="Year window label (distill mode)")
    ap.add_argument("--cohort", help="Mined revision cohort directory (required for --mode distill)")
    ap.add_argument("--referee-skill", help="Path to distilled <journal>-referee/SKILL.md (required for --mode referee)")
    ap.add_argument("--evidence", help="Optional path to <journal>-evidence-*.md (referee mode)")
    ap.add_argument("--manuscript", help="Path to user's manuscript .tex (required for --mode referee)")
    ap.add_argument("--images", nargs="*", default=[], help="Optional rendered manuscript figure PNGs (referee mode)")
    ap.add_argument("--focus", default="", help="Optional extra user instructions")
    ap.add_argument("--out", required=True, help="Output Markdown file path")
    ap.add_argument("--model", default="", help="Optional Codex model override")
    ap.add_argument("--effort", choices=["low", "medium", "high"], default="high", help="Codex reasoning effort (default: high)")
    ap.add_argument("--timeout", type=int, default=900, help="Timeout in seconds (default: 900)")
    ap.add_argument("--dry-run", action="store_true", help="Print resolved command and prompt without executing Codex")
    args = ap.parse_args()

    out_path = Path(args.out).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    log_path = out_path.with_suffix(out_path.suffix + ".log")
    meta_path = out_path.with_suffix(out_path.suffix + ".meta.json")

    attached_images: list[Path] = []
    if args.mode == "distill":
        if not args.cohort:
            ap.error("--cohort is required for --mode distill")
        cohort_dir = Path(args.cohort).expanduser().resolve()
        if not cohort_dir.is_dir():
            print(f"[error] Cohort directory not found: {cohort_dir}", file=sys.stderr)
            return 2
        workdir = cohort_dir
        prompt = build_distill_prompt(cohort_dir, args.journal, args.years, args.focus)
    else:
        if not args.referee_skill or not args.manuscript:
            ap.error("--referee-skill and --manuscript are required for --mode referee")
        skill_path = Path(args.referee_skill).expanduser().resolve()
        ms_path = Path(args.manuscript).expanduser().resolve()
        ev_path = Path(args.evidence).expanduser().resolve() if args.evidence else None
        if not skill_path.exists():
            print(f"[error] Referee skill not found: {skill_path}", file=sys.stderr)
            return 2
        if not ms_path.exists():
            print(f"[error] Manuscript not found: {ms_path}", file=sys.stderr)
            return 2
        for im in args.images:
            ip = Path(im).expanduser().resolve()
            if ip.exists():
                attached_images.append(ip)
        workdir = ms_path.parent if ms_path.is_file() else ms_path
        prompt = build_referee_prompt(skill_path, ev_path, ms_path, args.journal, attached_images, args.focus)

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
        "disabled",
        "-C",
        str(workdir),
        "-o",
        str(out_path),
    ]
    if args.model:
        cmd.extend(["-m", args.model])
    for ip in attached_images:
        cmd.extend(["-i", str(ip)])
    cmd.append("-")

    if args.dry_run:
        print("=== DRY RUN COMMAND ===")
        print(" ".join(cmd))
        print("\n=== PROMPT PREVIEW (first 60 lines) ===")
        print("\n".join(prompt.splitlines()[:60]))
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
            "journal": args.journal,
            "workdir": str(workdir),
            "exit_code": 124,
            "timed_out": True,
            "duration_sec": duration,
            "log_file": str(log_path),
        }
        meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[error] Codex {args.mode} timed out after {args.timeout}s. Log: {log_path}", file=sys.stderr)
        return 124

    ok = returncode == 0 and out_path.exists() and out_path.stat().st_size > 0
    meta = {
        "mode": args.mode,
        "journal": args.journal,
        "workdir": str(workdir),
        "effort": args.effort,
        "model_override": args.model or None,
        "attached_images": [str(p) for p in attached_images],
        "exit_code": returncode,
        "timed_out": False,
        "duration_sec": duration,
        "output_file": str(out_path),
        "output_bytes": out_path.stat().st_size if out_path.exists() else 0,
        "log_file": str(log_path),
    }
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if not ok:
        print(f"[error] Codex {args.mode} failed (exit={returncode}, duration={duration}s). See {log_path}", file=sys.stderr)
        tail = "\n".join(log_path.read_text(encoding="utf-8", errors="replace").splitlines()[-35:])
        print(tail, file=sys.stderr)
        return returncode or 1

    print(f"Codex {args.mode} completed in {duration}s ({meta['output_bytes']} bytes).")
    print(f"Report: {out_path}")
    print(f"Log:    {log_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
