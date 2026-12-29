---
name: math-paper-style-benchmark
description: >-
  Benchmark and polish computational and applied mathematics manuscripts against
  authoritative top-journal literature (Inverse Problems, SIAP, SINUM, SISC, SIIMS).
  Use when drafting, structuring, revising, or auditing an academic or
  computational-math paper's abstract, narrative arc, theorem-proof cadence,
  numerical experiment prose, captions, tables, or journal conventions
  (计算数学论文写作、摘要润色与改写、对标权威文献风格).
---

# Authoritative-Literature Style Benchmarking for Math Papers

Do not polish a computational mathematics manuscript solely by local grammar or
factual checking. Calibrate the entire manuscript against authentic papers from
the target journal and subfield.

## Step 1: Build or Load a Joint AGY + Codex Reference Benchmark

Before drafting major sections or doing a holistic revision pass:

1. Check if the workspace already contains a persisted Style Dossier at
   `<workspace>/.comp-math-benchmark/<venue-slug>/style-dossier.md` (or a
   journal-specific suite dossier such as `siap-dossier.md` or `sinum-dossier.md` and
   `QUANT_PROFILE.md` produced by `siap-study` / `sinum-study` / `math-literature-co-study`).
   If so, load both its qualitative consensus rules AND its quantitative target
   bands (IQR P25–P75 for Abstract words, Introduction word/share budget,
   section proportions, and caption length), treating IQR bands as diagnostic
   targets rather than rigid quotas.
2. Otherwise, activate the target journal's study skill (e.g., **`siap-study`** for *SIAP* or **`sinum-study`**
   for *SINUM*) or **`math-literature-co-study`** to curate authoritative
   reference papers, compute quantitative telemetry via `quant_profile_corpus.py`,
   run **AGY + Codex** independently (`run_codex_study.py --mode study`), and
   reconcile their findings into `style-dossier.md` across five dimensions:
   - **Narrative & introduction cadence**: How motivation, prior work, main
     contributions, and paper organization are paced without hype or excessive
     bullet lists.
   - **Theory & proof rhythm**: How assumptions, lemmas, theorems, propositions,
     corollaries, and remarks are introduced, sequenced, and connected; how
     proofs track constants concisely without textbook hand-holding;
     confirmation that theorem headers remain unlabelled (`Theorem 4.2.`).
   - **Numerical experiment design & presentation**: How discretizations and
     algorithms are described mathematically (no commercial software/solver
     product names), how the verification → canonical → stress → ablation
     ladder directly tests theoretical claims, and how metrics/errors are
     reported compactly.
   - **Figures, tables, and back matter**: Caption length (1--2 lines), table
     density and significant digits, authentic target-journal visual figure
     grammar (fed into `math-publication-figures`), and ending structure
     (transition straight from Discussion/Conclusion/Acknowledgments to
     References without portal metadata sections).
   - **Venue conventions & guardrail flags**: Document-class norms and explicit
     flags for any preprint habits that conflict with `rules/AGENTS.md`.

Summarize the reconciled `style-dossier.md` (consensus benchmarks,
complementary AGY/Codex insights, and any open trade-offs) before applying
large edits so the user can confirm venue-specific preferences.

## Step 2: Polish Manuscript Texture Against the Benchmark

Align the draft across all sections rather than patching isolated sentences:

- **Abstract**: Calibrate abstract length, narrative progression, symbol/number
  restraint, and claim precision directly against the target journal's
  `style-dossier.md` rather than forcing a rigid boilerplate template.
- **Section openings**: Replace software/implementation announcements with crisp
  mathematical algorithm descriptions (basis, quadrature, time integrator class,
  nonlinear solver, stopping tolerance).
- **Theorem-like environments**: Strip AI-style explanatory `[...]` subtitles
  from `theorem`, `lemma`, `proposition`, `corollary`, and `assumption` blocks
  (keeping only classical names or citations); carry conceptual signposting in
  the preceding prose sentence.
- **Captions vs. body text**: Trim every `\caption{...}` to 1--2 lines naming
  only the figure/table subject and `(a)`--`(c)` panel mapping; relocate
  parameter values, curve/color explanations, and takeaway analysis into the
  referencing paragraph.
- **Back matter hygiene**: Remove unrequested `Data availability statement`,
  `Competing interests`, or similar submission-portal sections from the `.tex`
  source.

## Step 3: Run Pre-Submission LaTeX Style Audit

After editing, run an automated check on the target `.tex` file(s) and fix every
unjustified hit:

```bash
TEX="path/to/manuscript.tex"

# 1. Check for software, language, or solver product mentions
grep -niE '\b(matlab|r20[0-9]{2}[ab]?|python|scipy|numpy|matplotlib|pytorch|julia|ode15s|ode45|fminunc|lsqnonlin)\b' "$TEX"

# 2. Check for optional [...] titles on theorem-like environments
grep -nE '\\begin\{(theorem|lemma|proposition|corollary|assumption|definition)\}\[' "$TEX"

# 3. Inspect all captions for length (> ~2 lines / > ~180 chars), handling nested braces and optional [...]
python3 -c '
import re, sys

raw = open(sys.argv[1], encoding="utf-8").read()
text = re.sub(r"(?<!\\)(?:\\\\)*%[^\n]*", lambda m: m.group(0)[:m.group(0).index("%")], raw)

def read_balanced(s, idx, open_ch, close_ch):
    depth = brace = 0
    i, n = idx, len(s)
    while i < n:
        ch = s[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if open_ch == "[" and ch == "{":
            brace += 1
        elif open_ch == "[" and ch == "}" and brace > 0:
            brace -= 1
        elif brace == 0 and ch == open_ch:
            depth += 1
        elif brace == 0 and ch == close_ch:
            depth -= 1
            if depth == 0:
                return s[idx + 1 : i], i + 1
        i += 1
    return None, idx

for m in re.finditer(r"(?<!\\)(?:\\\\)*\\caption\*?(?=\s*[\[\{])", text):
    i = m.end()
    while i < len(text) and text[i].isspace():
        i += 1
    if i < len(text) and text[i] == "[":
        _, i = read_balanced(text, i, "[", "]")
        while i < len(text) and text[i].isspace():
            i += 1
    if i < len(text) and text[i] == "{":
        body, _ = read_balanced(text, i, "{", "}")
        if body is not None:
            c = " ".join(body.split())
            if len(c) > 180:
                line = text.count("\n", 0, m.start()) + 1
                print(f"L{line} LONG CAPTION ({len(c)} chars): {c[:140]}...")
' "$TEX"

# 4. Check for submission-portal boilerplate sections
grep -niE 'data availability|competing interests|conflict of interest|ethical approval|credit authorship' "$TEX"
```

Verify that every remaining match is explicitly justified (e.g., a classical
theorem attribution like `[Gauss--Bonnet]` or a BibTeX entry), then recompile
LaTeX cleanly and confirm zero new layout or overfull-box regressions. When a
project `style-dossier.md` exists, optionally run an independent post-revision
Codex referee check (`math-literature-co-study`'s `run_codex_study.py --mode
review`) to catch remaining subtle alignment or rigor gaps before finalizing.
