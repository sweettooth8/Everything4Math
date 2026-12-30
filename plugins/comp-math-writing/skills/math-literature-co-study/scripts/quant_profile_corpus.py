#!/usr/bin/env python3
"""Deterministic 4-layer quantitative profiler for computational mathematics corpora
and target LaTeX manuscripts.

Computes:
  Layer 1 — Macro & Section-by-Section Word Budget (Abstract, Intro, Preliminaries,
            Method, Theory, Numerical Experiments, Conclusion, Appendix; Intro theorem
            preview rate; source mode tex/pdf).
  Layer 2 — Mathematical Apparatus & Rigor Density (Theorem/Lemma/Prop/Cor/Assump/
            Def/Remark/Algorithm counts resolving custom \\newtheorem aliases, display
            equations, theory-to-numerics ratio, citation anatomy).
  Layer 3 — Visual Asset Inventory & 7-Class Figure / 3-Class Table Proportions
            (figures/paper, subpanels/figure, caption word/line lengths, markup split,
            deterministic cue pre-classification + optional AGY/Codex verified visual
            annotations via --annotations).
  Layer 4 — Optional Tier-2 vs. Tier-1 Baseline Delta AND Target-Manuscript Deviation
            Audit (comparing user's .tex draft against IQR P25-P75 target bands with
            anti-dogmatism guardrails).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import sys
from pathlib import Path
from typing import Any

FIGURE_CLASSES: list[tuple[str, str]] = [
    ("convergence", "Convergence / Error-Decay Curves"),
    ("field_mesh", "2D/3D Field, Solution & Mesh Plots"),
    ("time_evolution", "Time-Evolution & Structure/Invariant Traces"),
    ("spectral_conditioning", "Spectral, Conditioning & Linear-Algebra Diagnostics"),
    ("cost_efficiency", "Cost, Efficiency & Scalability Plots"),
    ("statistical_ablation", "Statistical, Parametric & Ablation Plots"),
    ("schematic_diagram", "Schematic, Geometry & Algebraic Diagrams"),
    ("other", "Other / Unclassified"),
]

TABLE_CLASSES: list[tuple[str, str]] = [
    ("convergence_eoc", "Convergence / EOC Rate Tables"),
    ("performance_cost", "Solver Performance / Iteration / Runtime Tables"),
    ("comparison_summary", "Problem / Method / Literature Comparison Tables"),
    ("other", "Other / Unclassified"),
]

CANONICAL_THM_KINDS = (
    "theorem",
    "lemma",
    "proposition",
    "corollary",
    "assumption",
    "definition",
    "remark",
    "algorithm",
)

SECTION_BUCKETS = (
    "introduction",
    "preliminaries_model",
    "method_algorithm",
    "theory_analysis",
    "numerical_experiments",
    "conclusion",
    "appendix",
    "other_body",
)

SECTION_LABELS = {
    "introduction": "Introduction",
    "preliminaries_model": "Preliminaries / Model / Notation",
    "method_algorithm": "Method / Discretization / Algorithm",
    "theory_analysis": "Theoretical Analysis & Proofs",
    "numerical_experiments": "Numerical Experiments",
    "conclusion": "Conclusion / Discussion",
    "appendix": "Appendix",
    "other_body": "Other Body Sections",
}


# ---------------------------------------------------------------------------
# Basic LaTeX parsing helpers
# ---------------------------------------------------------------------------

def strip_tex_comments(raw: str) -> str:
    clean = re.sub(
        r"(?<!\\)(?:\\\\)*%[^\n]*",
        lambda m: m.group(0)[: m.group(0).index("%")],
        raw,
    )
    # Draft tables, proofs and even whole sections can be disabled in the source.
    clean = re.sub(r"\\begin\{comment\}.*?\\end\{comment\}", "\n", clean, flags=re.S)
    # Only handle simple false blocks without nested or alternative branches.
    return re.sub(r"\\iffalse\b(?:(?!\\(?:if\w*|else|fi)\b).)*\\fi\b", "\n", clean, flags=re.S)


def read_balanced(s: str, idx: int, open_ch: str, close_ch: str) -> tuple[str | None, int]:
    depth = 0
    brace = 0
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


def find_main_tex(tex_dir: Path) -> Path | None:
    if tex_dir.is_file() and tex_dir.suffix.lower() == ".tex":
        return tex_dir
    tex_files = sorted(tex_dir.rglob("*.tex"))
    if not tex_files:
        return None
    scored: list[tuple[int, int, Path]] = []
    for tf in tex_files:
        try:
            content = strip_tex_comments(tf.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            continue
        score = 0
        if "\\documentclass" in content:
            score += 10
        if "\\begin{document}" in content:
            score += 10
        if "\\begin{abstract}" in content or "\\section" in content:
            score += 3
        # A short multi-file article can be bundled with longer standalone notes.
        if tf.stem.lower() in {"main", "paper", "manuscript"} and re.search(r"\\(?:input|include)\s*\{", content):
            score += 4
        # Some JCP uploads include a standalone response with its own preamble.
        if re.fullmatch(r"(?:response|rebuttal|reply|cover[-_ ]?letter)(?:[-_ ].*)?", tf.stem, re.I):
            score -= 5
        scored.append((score, len(content), tf))
    scored.sort(key=lambda t: (t[0], t[1]), reverse=True)
    return scored[0][2] if scored else None


def expand_tex_inputs(main_tex: Path, base_dir: Path, visited: set[Path], depth: int = 0) -> str:
    if depth > 6 or main_tex.resolve() in visited:
        return ""
    visited.add(main_tex.resolve())
    try:
        raw = main_tex.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return ""
    clean = strip_tex_comments(raw)

    def repl(match: re.Match[str]) -> str:
        rel = match.group(1).strip()
        cand = main_tex.parent / rel
        if cand.suffix == "":
            cand = cand.with_suffix(".tex")
        if not cand.exists():
            cand = base_dir / rel
            if cand.suffix == "":
                cand = cand.with_suffix(".tex")
        if cand.exists() and cand.is_file():
            return "\n" + expand_tex_inputs(cand, base_dir, visited, depth + 1) + "\n"
        return match.group(0)

    return re.sub(r"\\(?:input|include)\{([^}]+)\}", repl, clean)


def strip_display_math_and_code(tex: str) -> str:
    s = tex
    # Remove tikz / pgfplots / verbatim / bibliography blocks
    for env in (
        "tikzpicture",
        "axis",
        "loglogaxis",
        "semilogyaxis",
        "semilogxaxis",
        "thebibliography",
        "verbatim",
        "lstlisting",
        "comment",
    ):
        s = re.sub(rf"\\begin\{{{env}\*?\}}.*?\\end\{{{env}\*?\}}", " ", s, flags=re.S)
    # Remove display math environments
    for env in ("equation", "align", "gather", "multline", "eqnarray", "flalign", "alignat", "displaymath"):
        s = re.sub(rf"\\begin\{{{env}\*?\}}.*?\\end\{{{env}\*?\}}", " ", s, flags=re.S)
    s = re.sub(r"\\\[.*?\\\]", " ", s, flags=re.S)
    s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.S)
    return s


def count_prose_words_tex(tex: str) -> int:
    s = strip_display_math_and_code(tex)
    # Remove figure/table float bodies from section prose counts? Keep captions out of prose
    s = re.sub(r"\\begin\{(?:figure|table)\*?\}.*?\\end\{(?:figure|table)\*?\}", " ", s, flags=re.S)
    # Replace inline math spans with a single readable placeholder token
    s = re.sub(r"(?<!\\)\$[^$\n]+\$", " MATHTOKEN ", s)
    s = re.sub(r"\\\(.*?\\\)", " MATHTOKEN ", s, flags=re.S)
    # Remove non-prose commands with arguments
    s = re.sub(
        r"\\(?:label|ref|eqref|cref|Cref|pageref|cite|citet|citep|citeauthor|citeyear|bibliography|bibliographystyle|includegraphics|hspace|vspace|vskip|hskip|color|textcolor|url|href)\*?(?:\[[^\]]*\])?\{[^}]*\}",
        " ",
        s,
    )
    # Unwrap common text formatting commands while preserving inner words
    for _ in range(3):
        s = re.sub(r"\\(?:emph|textit|textbf|textrm|textsf|texttt|underline|mbox|text)\{([^{}]*)\}", r" \1 ", s)
    # Remove remaining TeX control sequences
    s = re.sub(r"\\begin\{[^}]+\}(?:\[[^\]]*\])?", " ", s)
    s = re.sub(r"\\end\{[^}]+\}", " ", s)
    s = re.sub(r"\\[A-Za-z@]+\*?", " ", s)
    s = re.sub(r"[{}\[\]~^_&]", " ", s)
    words = re.findall(r"\b[A-Za-z][A-Za-z0-9'-]*\b", s)
    return len(words)


def count_sentences(text: str) -> int:
    s = re.sub(r"(?<!\\)\$[^$\n]+\$", " X ", text)
    s = re.sub(r"\\[A-Za-z@]+\*?(?:\[[^\]]*\])?(?:\{[^}]*\})?", " ", s)
    # Protect common abbreviations
    for abbr in ("e.g.", "i.e.", "et al.", "cf.", "vs.", "Eq.", "Eqs.", "Fig.", "Figs.", "Thm.", "Sec.", "Sec.", "No.", "Vol.", "Dr.", "Prof."):
        s = s.replace(abbr, abbr.replace(".", ""))
    s = re.sub(r"\b[A-Z]\.", "A", s)
    parts = [p.strip() for p in re.split(r"[.!?]+(?:\s+|$)", s) if len(re.findall(r"[A-Za-z]{2,}", p)) >= 3]
    return max(1, len(parts)) if text.strip() else 0


def count_prose_words_plain(text: str) -> int:
    words = re.findall(r"\b[A-Za-z][A-Za-z0-9'-]*\b", text)
    return len(words)


# ---------------------------------------------------------------------------
# Heuristic classifiers (sections, theorems, figures, tables)
# ---------------------------------------------------------------------------

def classify_section_bucket(title: str, idx: int, in_appendix: bool, chunk_thm_count: int = 0, chunk_proof_count: int = 0) -> str:
    if in_appendix:
        return "appendix"
    t = title.lower().strip()
    if re.search(r"\bappendix", t):
        return "appendix"
    if re.search(r"\backnowledg", t):
        return "other_body"
    if idx == 0 and re.search(r"\b(?:intro|overview|motivation|background)", t):
        return "introduction"
    if re.search(r"\bintroduction\b", t):
        return "introduction"
    if re.search(r"\b(?:conclus|concluding|discussion|summary|outlook|future\s+work|final\s+remark)", t):
        return "conclusion"
    if re.search(
        r"\b(?:numerical|experiment|simulation|computational|example|benchmark|test\s+case|application|illustration|verification)",
        t,
    ):
        return "numerical_experiments"
    if re.search(
        r"\b(?:preliminar|notation|setting|setup|problem\s+formulation|problem\s+statement|continuous\s+problem|model|governing|background|mathematical\s+framework|functional\s+setting|function\s+space|assumptions?\b|related\s+work)",
        t,
    ):
        return "preliminaries_model"
    if re.search(
        r"\b(?:analy|convergen|error|stabil|well-?posed|exist|unique|proof|sharpness|regularit|theor|main\s+result|a\s*[~ ]?priori|a\s*[~ ]?posteriori|estimate|bound|optimality|consistency|inf-?sup|coerciv|dissipat|energy|superconvergen|solvability|duality|necessary\s+condition|axiom|rate\s+of)",
        t,
    ):
        return "theory_analysis"
    if re.search(
        r"\b(?:method|scheme|discret|algorithm|element|precondition|solver|formulation|construction|approximation|quadrature|splitting|integrat|interpolation|spline|basis|coupling|refinement|reconstruction|methodology)",
        t,
    ):
        return "method_algorithm"
    # Content-based fallback: sections containing proofs or >=2 theorem-like environments are Theory
    if chunk_proof_count >= 1 or chunk_thm_count >= 2:
        return "theory_analysis"
    return "other_body"


def build_theorem_env_map(preamble_and_body: str) -> dict[str, str]:
    """Map canonical + custom \\newtheorem aliases to canonical theorem-like kinds."""
    mapping: dict[str, str] = {}
    for k in CANONICAL_THM_KINDS:
        mapping[k] = k
        mapping[k.capitalize()] = k
    # Common abbreviations
    defaults = {
        "thm": "theorem",
        "theo": "theorem",
        "mainthm": "theorem",
        "lem": "lemma",
        "lemm": "lemma",
        "prop": "proposition",
        "cor": "corollary",
        "coro": "corollary",
        "corol": "corollary",
        "rem": "remark",
        "rmk": "remark",
        "ass": "assumption",
        "assump": "assumption",
        "assum": "assumption",
        "hyp": "assumption",
        "defn": "definition",
        "defi": "definition",
        "dfn": "definition",
        "alg": "algorithm",
        "algo": "algorithm",
    }
    mapping.update(defaults)
    # Parse explicit \newtheorem[*]{env}[counter]{Label}
    pat = re.compile(r"\\newtheorem\*?\{([^}]+)\}(?:\[[^\]]*\])?\{([^}]+)\}")
    for m in pat.finditer(preamble_and_body):
        env = m.group(1).strip()
        lbl = m.group(2).strip().lower()
        for kind in CANONICAL_THM_KINDS:
            if kind in lbl or (kind == "assumption" and "hypothes" in lbl):
                mapping[env] = kind
                break
    return mapping


def heuristic_classify_figure(caption: str, context: str, body: str) -> tuple[str, list[str]]:
    text = f"{caption} {context}".lower()
    scores: dict[str, float] = {k: 0.0 for k, _ in FIGURE_CLASSES if k != "other"}

    # 1. Convergence / error decay
    if re.search(
        r"\b(?:convergence|errors?\s+(?:vs|versus|against|in|decay|curve|history|norm|plot|order|rate|for|as\s+a\s+function)|eoc|order\s+of\s+convergence|rate\s+of\s+convergence|l\^?2\s+error|h\^?1\s+error|l\^?\\infty\s+error|relative\s+error|absolute\s+error|maximum\s+error|loglogaxis|semilogyaxis|temporal\s+error|spatial\s+error|fill\s+distance|truncation\s+error|approximation\s+error|quadrature\s+(?:nodes|rule)|step\s+size|polynomial\s+(?:interpolation|approximation)\s+(?:of|in))",
        text,
    ):
        scores["convergence"] += 3.0
    if re.search(r"loglogaxis|slope|O\(h|O\(\\tau|O\(N\^|dof|degrees\s+of\s+freedom|extra\s+error", text + " " + body, re.I):
        scores["convergence"] += 1.5

    # 2. 2D/3D field, solution, mesh
    if re.search(
        r"\b(?:mesh|triangulation|grid|contour|isoline|heatmap|surface|3d|2d\s+(?:solution|vortex|flow|field|profile|density)|velocity|pressure|vorticity|displacement|wave\s+function|density|interface|bubble|front|crack|fracture|adaptive\s+mesh|snapshot|profile|exact\s+solution|numerical\s+solution|reconstruction|phantom|field|shock|solution\s+at\s+t|numerical\s+evolutions?)",
        text,
    ):
        scores["field_mesh"] += 2.6

    # 3. Time evolution & structure/invariant traces
    if re.search(
        r"\b(?:energ(?:y|ies)|mass|volume\s+loss|entropy|momentum|hamiltonian|invariant|conservation|dissipation|vs\.?\s*time|over\s+time|versus\s+time|time\s+evolution|long-?time|t\s*=\s*0|up\s+to\s+t|residual\s+(?:history|evolution|decay)|blow-?up|stabiliz|trajector(?:y|ies)|contraction\s+of|u\(t\)\s*-\s*v\(t\)|\|u\(t\))",
        text,
    ):
        scores["time_evolution"] += 2.8

    # 4. Spectral / conditioning / linear algebra / stability regions
    if re.search(
        r"\b(?:eigenvalue|eigenvector|spectrum|spectra|singular\s+value|condition\s+number|conditioning|kappa|gmres|conjugate\s+gradient|cg\s+iter|iteration\s+count|krylov|precondition|ritz|pseudospectr|regions?\s+of\s+(?:absolute\s+)?stability|2-norm\s+of\s+.*?-1|lebesgue|\\lambda_n)",
        text,
    ):
        scores["spectral_conditioning"] += 3.0

    # 5. Cost / efficiency / scalability
    if re.search(
        r"\b(?:cpu\s+time|wall-?clock|runtime|run\s+time|compute\s+time|computational\s+cost|work-?precision|efficiency|speedup|scalability|scaling|pareto|execution\s+time|flops|memory|throughput)",
        text,
    ):
        scores["cost_efficiency"] += 3.0

    # 6. Statistical / parametric / ablation
    if re.search(
        r"\b(?:histogram|distribution|boxplot|box\s+plot|violin|variance|quantile|confidence|monte\s+carlo|qmc|sensitivity|ablation|parameter\s+study|bar\s+chart|different\s+values\s+of|with\s+different\s+\\?(?:beta|alpha|sigma|gamma|epsilon|nu|mu)|various\s+\\alpha|various\s+\\sigma|noise\s+level)",
        text,
    ):
        scores["statistical_ablation"] += 2.5

    # 7. Schematic / geometry / algebraic diagram
    if re.search(
        r"\b(?:schematic|illustration|diagram|geometry|computational\s+domain|domain\s+\\omega|stencil|degrees\s+of\s+freedom|dof\s+diagram|singular\s+vertex|simplex|tetrahedr|triangle\s+k|flowchart|workflow|tikzcd|complex|bgg|subtriangulation|boundary\s+condition|level\s+sets?|l\\'evy\s+area|brownian\s+path|visualization\s+of\s+the\s+minimization)",
        text,
    ):
        scores["schematic_diagram"] += 2.8
    if "\\begin{tikzcd}" in body:
        scores["schematic_diagram"] += 3.0
    if "\\begin{tikzpicture}" in body and not re.search(r"\\begin\{(?:axis|loglogaxis|semilogyaxis|semilogxaxis)\}", body):
        scores["schematic_diagram"] += 1.5

    ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    if ranked[0][1] < 1.5:
        return "other", []
    top_class = ranked[0][0]
    secondary = [k for k, v in ranked[1:3] if v >= 2.0]
    return top_class, secondary


def heuristic_classify_table(caption: str, body: str) -> str:
    text = f"{caption} {body[:600]}".lower()
    if re.search(r"\b(eoc|order|rate|convergence|l\^?2|h\^?1|l\^?\\infty|error)\b", text):
        return "convergence_eoc"
    if re.search(r"\b(iter|cpu|time|sec|wall|flops|dof|cond|kappa|memory|speedup|gmres|cg|newton|solver)\b", text):
        return "performance_cost"
    if re.search(r"\b(summary|comparison|overview|setting|parameter|notation|literature|method|space|property)\b", text):
        return "comparison_summary"
    return "other"


# ---------------------------------------------------------------------------
# Per-paper LaTeX extraction
# ---------------------------------------------------------------------------

def extract_caption_and_label(block: str) -> tuple[str, str]:
    cap_text = ""
    for m in re.finditer(r"(?<!\\)(?:\\\\)*\\caption\*?(?=\s*[\[\{])", block):
        i = m.end()
        while i < len(block) and block[i].isspace():
            i += 1
        if i < len(block) and block[i] == "[":
            _, i = read_balanced(block, i, "[", "]")
            while i < len(block) and block[i].isspace():
                i += 1
        if i < len(block) and block[i] == "{":
            body, _ = read_balanced(block, i, "{", "}")
            if body is not None:
                # Prefer outer/main figure caption (usually last in figure block)
                cap_text = " ".join(body.split())
    lbl_m = re.search(r"\\label\{([^}]+)\}", block)
    label = lbl_m.group(1).strip() if lbl_m else ""
    return cap_text, label


def count_subpanels_in_figure(block: str) -> int:
    n_subfig_env = len(re.findall(r"\\begin\{subfigure\}", block))
    n_subfloat = len(re.findall(r"\\subfloat\b|\\subfigure\b", block))
    n_inc = len(re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{[^}]+\}", block))
    n_axis = len(re.findall(r"\\begin\{(?:axis|loglogaxis|semilogyaxis|semilogxaxis)\}", block))
    n_mini = len(re.findall(r"\\begin\{minipage\}", block))
    candidates = [x for x in (n_subfig_env, n_subfloat, n_inc, n_axis) if x > 0]
    if candidates:
        return max(candidates)
    if n_mini > 1:
        return n_mini
    return 1


def find_label_context(body: str, label: str) -> str:
    if not label:
        return ""
    escaped = re.escape(label)
    snippets: list[str] = []
    for m in re.finditer(rf"\\(?:ref|cref|Cref|figref|autoref)\{{[^}}]*{escaped}[^}}]*\}}", body):
        start = max(0, m.start() - 180)
        end = min(len(body), m.end() + 240)
        snippets.append(" ".join(body[start:end].split()))
        if len(snippets) >= 2:
            break
    return " ".join(snippets)


def extract_citations(tex: str) -> set[str]:
    keys: set[str] = set()
    for m in re.finditer(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", tex):
        for k in m.group(1).split(","):
            k = k.strip()
            if k:
                keys.add(k)
    return keys


def profile_tex_paper(
    paper_id: str,
    title: str,
    year: int | None,
    venue: str,
    tex_source: Path,
    pdf_pages: int = 0,
    fallback_abstract: str = "",
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    main_tex = find_main_tex(tex_source)
    if main_tex is None:
        raise FileNotFoundError(f"No .tex file found in {tex_source}")
    base_dir = tex_source if tex_source.is_dir() else tex_source.parent
    full_tex = expand_tex_inputs(main_tex, base_dir, set())

    doc_start = full_tex.find("\\begin{document}")
    # A preamble macro may contain the closing token as replacement text.
    doc_end = full_tex.find("\\end{document}", max(doc_start, 0))
    preamble = full_tex[:doc_start] if doc_start != -1 else ""
    body = full_tex[doc_start + len("\\begin{document}") : doc_end if doc_end != -1 else len(full_tex)] if doc_start != -1 else full_tex

    # Some authors place the appendix and its figures after the references.
    bibliography = re.compile(
        r"\\begin\{thebibliography\}.*?\\end\{thebibliography\}"
        r"|\\bibliography\s*\{[^}]*\}|\\printbibliography\b(?:\[[^\]]*\])?", re.S
    )
    bib_text = "\n".join(bibliography.findall(body))
    body_nobib = bibliography.sub("\n", body)

    # Abstract (check body, preamble, \abstract{}, \section*{Abstract}, then arXiv metadata fallback)
    abstract = ""
    abs_m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", full_tex, re.S)
    if abs_m:
        abstract = " ".join(abs_m.group(1).split())
    else:
        alt_abs = re.search(r"\\(?:RRabstract|abstract)\{", full_tex)
        if alt_abs:
            ab, _ = read_balanced(full_tex, alt_abs.end() - 1, "{", "}")
            if ab:
                abstract = " ".join(ab.split())
    if not abstract and fallback_abstract:
        abstract = fallback_abstract.strip()

    abstract_words = count_prose_words_tex(abstract) if abstract else 0
    abstract_sentences = count_sentences(abstract) if abstract else 0

    # Remove abstract from body_for_sections to avoid double-counting
    body_main = re.sub(r"\\begin\{abstract\}.*?\\end\{abstract\}", " ", body_nobib, flags=re.S)
    # thm-restate declares the statement once. Later \name* calls just repeat it.
    body_main = re.sub(
        r"\\begin\{restatable\*?\}\s*(\[[^\]]*\])?\s*\{([\w*]+)\}\s*\{[^}]+\}",
        r"\\begin{\2}\1", body_main,
    )

    # Locate \appendix marker
    app_m = re.search(r"\\appendix\b", body_main)
    app_pos = app_m.start() if app_m else len(body_main) + 1

    # Top-level sections & subsections
    sec_matches = list(re.finditer(r"\\section\*?(?:\[[^\]]*\])?\{", body_main))
    subsec_count = len(re.findall(r"\\subsection\*?(?:\[[^\]]*\])?\{", body_main))
    thm_map = build_theorem_env_map(full_tex)

    bucket_words: dict[str, int] = {b: 0 for b in SECTION_BUCKETS}
    section_details: list[dict[str, Any]] = []
    intro_text = ""
    intro_subsecs = 0
    intro_paragraphs = 0
    intro_cites = 0
    main_theorem_in_intro = False

    if sec_matches:
        for i_s, sm in enumerate(sec_matches):
            sec_title, title_end = read_balanced(body_main, sm.end() - 1, "{", "}")
            sec_title = " ".join((sec_title or "").split())
            sec_end = sec_matches[i_s + 1].start() if i_s + 1 < len(sec_matches) else len(body_main)
            sec_chunk = body_main[title_end:sec_end]
            in_app = sm.start() >= app_pos
            chunk_proofs = len(re.findall(r"\\begin\{proof\}", sec_chunk))
            chunk_thms = sum(
                1
                for em in re.finditer(r"\\begin\{([A-Za-z0-9_*]+)\}", sec_chunk)
                if thm_map.get(em.group(1).rstrip("*")) in ("theorem", "lemma", "proposition", "corollary")
            )
            bucket = classify_section_bucket(sec_title, i_s, in_app, chunk_thm_count=chunk_thms, chunk_proof_count=chunk_proofs)
            w = count_prose_words_tex(sec_chunk)
            bucket_words[bucket] += w
            section_details.append({"title": sec_title, "bucket": bucket, "words": w})
            if bucket == "introduction" and not intro_text:
                intro_text = sec_chunk
                intro_subsecs = len(re.findall(r"\\subsection\*?(?:\[[^\]]*\])?\{", sec_chunk))
                intro_cites = len(extract_citations(sec_chunk))
                # Count non-trivial paragraphs separated by blank lines
                paras = [p for p in re.split(r"\n\s*\n+", sec_chunk.strip()) if count_prose_words_tex(p) >= 15]
                intro_paragraphs = max(1, len(paras)) if w > 0 else 0
                for em in re.finditer(r"\\begin\{([A-Za-z0-9_*]+)\}", sec_chunk):
                    if thm_map.get(em.group(1).rstrip("*")) in ("theorem", "proposition", "corollary"):
                        main_theorem_in_intro = True
                        break
    else:
        bucket_words["other_body"] = count_prose_words_tex(body_main)

    total_body_words = sum(bucket_words.values())
    if total_body_words == 0:
        total_body_words = count_prose_words_tex(body_main)

    section_shares = {
        b: round(100.0 * bucket_words[b] / total_body_words, 2) if total_body_words > 0 else 0.0
        for b in SECTION_BUCKETS
    }

    # Theorem-like counts (resolving custom \newtheorem aliases)
    thm_counts: dict[str, int] = {k: 0 for k in CANONICAL_THM_KINDS}
    thm_opt_titles = 0
    for em in re.finditer(r"\\begin\{([A-Za-z0-9_*]+)\}\s*(\[[^\]]*\])?", body_main):
        raw_env = em.group(1).rstrip("*")
        kind = thm_map.get(raw_env)
        if kind:
            thm_counts[kind] += 1
            if em.group(2):
                thm_opt_titles += 1
    thm_total = sum(thm_counts.values())

    # Numbered display equations (non-starred)
    num_eqs = len(
        re.findall(r"\\begin\{(?:equation|align|gather|multline|eqnarray|flalign)\}", body_main)
    )

    # Citations
    all_cite_keys = extract_citations(body_main)
    total_cites = len(all_cite_keys)
    # Count bibitems if embedded
    bibitem_count = len(re.findall(r"\\bibitem\b", bib_text))
    if total_cites == 0 and bibitem_count > 0:
        total_cites = bibitem_count

    # Figures & Tables
    fig_records: list[dict[str, Any]] = []
    fig_blocks = list(re.finditer(r"\\begin\{figure\*?\}(.*?)\\end\{figure\*?\}", body_main, re.S))
    pgf_figs = 0
    tikz_figs = 0
    inc_figs = 0
    multi_panel_figs = 0
    caption_words_list: list[int] = []
    caption_lines_list: list[int] = []

    for idx_f, fm in enumerate(fig_blocks, 1):
        fbody = fm.group(1)
        cap, lbl = extract_caption_and_label(fbody)
        subpanels = count_subpanels_in_figure(fbody)
        if subpanels > 1:
            multi_panel_figs += 1
        has_pgf = bool(re.search(r"\\begin\{(?:axis|loglogaxis|semilogyaxis|semilogxaxis)\}", fbody))
        has_tikz = "\\begin{tikzpicture}" in fbody
        has_inc = "\\includegraphics" in fbody
        if has_pgf:
            pgf_figs += 1
            markup = "pgfplots"
        elif has_tikz and not has_inc:
            tikz_figs += 1
            markup = "tikz"
        elif has_inc:
            inc_figs += 1
            markup = "includegraphics"
        else:
            markup = "other"

        cap_w = count_prose_words_tex(cap) if cap else 0
        cap_lines = max(1, math.ceil(len(cap) / 88.0)) if cap else 0
        if cap:
            caption_words_list.append(cap_w)
            caption_lines_list.append(cap_lines)

        ctx = find_label_context(body_main, lbl)
        p_class, sec_classes = heuristic_classify_figure(cap, ctx, fbody)
        fig_records.append(
            {
                "paper_id": paper_id,
                "fig_index": idx_f,
                "label": lbl,
                "subpanels": subpanels,
                "markup": markup,
                "caption": cap[:400],
                "caption_words": cap_w,
                "caption_est_lines": cap_lines,
                "primary_class": p_class,
                "secondary_classes": sec_classes,
                "subpanel_classes": [p_class] * subpanels,
                "classification_source": "heuristic_tex",
            }
        )

    tab_records: list[dict[str, Any]] = []
    tab_blocks = list(re.finditer(r"\\begin\{table\*?\}(.*?)\\end\{table\*?\}", body_main, re.S))
    for idx_t, tm in enumerate(tab_blocks, 1):
        tbody = tm.group(1)
        cap, lbl = extract_caption_and_label(tbody)
        cap_w = count_prose_words_tex(cap) if cap else 0
        cap_lines = max(1, math.ceil(len(cap) / 88.0)) if cap else 0
        if cap:
            caption_words_list.append(cap_w)
            caption_lines_list.append(cap_lines)
        t_class = heuristic_classify_table(cap, tbody)
        tab_records.append(
            {
                "paper_id": paper_id,
                "table_index": idx_t,
                "label": lbl,
                "caption": cap[:400],
                "caption_words": cap_w,
                "caption_est_lines": cap_lines,
                "primary_class": t_class,
                "classification_source": "heuristic_tex",
            }
        )

    fig_count = len(fig_records)
    total_subpanels = sum(f["subpanels"] for f in fig_records)
    tab_count = len(tab_records)

    theory_words = bucket_words["theory_analysis"]
    numerics_words = bucket_words["numerical_experiments"]
    pure_theory = (fig_count == 0 and tab_count == 0 and numerics_words == 0)
    theory_numerics_ratio = (
        round(theory_words / numerics_words, 2) if numerics_words >= 50 else None
    )

    docclass_m = re.search(r"\\documentclass(?:\[[^\]]*\])?\{([^}]+)\}", preamble)
    docclass = docclass_m.group(1).strip() if docclass_m else "unknown"

    paper_metrics = {
        "id": paper_id,
        "title": title,
        "year": year,
        "venue": venue,
        "source_mode": "tex",
        "documentclass": docclass,
        "pages": pdf_pages,
        "total_body_words": total_body_words,
        "abstract_words": abstract_words,
        "abstract_sentences": abstract_sentences,
        "abstract_share_pct": round(100.0 * abstract_words / total_body_words, 2) if total_body_words > 0 else 0.0,
        "intro_words": bucket_words["introduction"],
        "intro_share_pct": section_shares["introduction"],
        "intro_paragraphs": intro_paragraphs,
        "intro_subsections": intro_subsecs,
        "intro_citations": intro_cites,
        "main_theorem_in_intro": main_theorem_in_intro,
        "top_sections": len(sec_matches),
        "subsections": subsec_count,
        "section_words": bucket_words,
        "section_shares_pct": section_shares,
        "has_appendix": bucket_words["appendix"] > 0,
        "theorem_counts": thm_counts,
        "theorem_total": thm_total,
        "theorem_per_1k_words": round(1000.0 * thm_total / total_body_words, 2) if total_body_words > 0 else 0.0,
        "theorem_opt_titles": thm_opt_titles,
        "numbered_equations": num_eqs,
        "equations_per_1k_words": round(1000.0 * num_eqs / total_body_words, 2) if total_body_words > 0 else 0.0,
        "total_citations": total_cites,
        "intro_citation_share_pct": round(100.0 * intro_cites / total_cites, 2) if total_cites > 0 else 0.0,
        "pure_theory": pure_theory,
        "theory_to_numerics_ratio": theory_numerics_ratio,
        "figure_count": fig_count,
        "total_subpanels": total_subpanels,
        "avg_subpanels_per_figure": round(total_subpanels / fig_count, 2) if fig_count > 0 else 0.0,
        "multi_panel_figure_count": multi_panel_figs,
        "table_count": tab_count,
        "caption_mean_words": round(statistics.mean(caption_words_list), 1) if caption_words_list else 0.0,
        "caption_median_words": round(statistics.median(caption_words_list), 1) if caption_words_list else 0.0,
        "caption_mean_lines": round(statistics.mean(caption_lines_list), 2) if caption_lines_list else 0.0,
        "markup_counts": {"pgfplots": pgf_figs, "tikz": tikz_figs, "includegraphics": inc_figs},
        "section_outline": section_details[:30],
    }
    return paper_metrics, fig_records, tab_records


def profile_pdf_text_paper(
    paper_id: str,
    title: str,
    year: int | None,
    venue: str,
    text_path: Path,
    pdf_pages: int = 0,
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    """Fallback quantitative profiler for PDF-only papers via pdftotext output."""
    raw = text_path.read_text(encoding="utf-8", errors="replace")
    # Preserve headings at page boundaries but drop isolated page footers.
    raw = re.sub(r"(?m)^\d+[ \t]*\n+(?=\f)", "", raw).replace("\f", "\n")
    # Drop References section at end
    ref_m = re.search(r"(?m)^\s*(?:\d+\.?\s+)?(?:REFERENCES|References)\s*$", raw)
    body = raw[: ref_m.start()] if ref_m else raw

    # Abstract
    abs_m = re.search(r"(?is)\bAbstract\.?\s*(.*?)(?=\n\s*(?:Key\s*words|AMS\s+subject|1\.?\s+Introduction|\n\s*1\s+Introduction))", body)
    abstract = " ".join(abs_m.group(1).split()) if abs_m else ""
    abstract_words = count_prose_words_plain(abstract)
    abstract_sentences = count_sentences(abstract)

    # Numbered top-level sections: standalone ("1 Introduction") OR SIAM run-in ("1. Introduction. In this...")
    sec_pat = re.compile(
        r"(?m)^(\d+)\.\s+([A-Z][A-Za-z0-9 ,\-–:/()]{2,65})\.(?=\s|$)|^(\d+)\.?\s+([A-Z][A-Za-z0-9 ,\-–:/()]{2,70})$"
    )
    # Some PDFs place the section number (and even the first subsection
    # number) on separate lines. Prefer these headings over algorithm steps.
    split_headings = list(re.finditer(
        r"(?m)^(\d+)\n(?:\1\.1\n)?\n([A-Z][A-Za-z0-9 ,\-–:/()]{2,70})$", body
    ))
    start = next((i for i, m in enumerate(split_headings)
                  if m.group(1) == "1" and m.group(2).strip().lower() == "introduction"), None)
    raw_secs = list(sec_pat.finditer(body))
    if start is not None and any(m.group(1) == "2" for m in split_headings[start + 1:]):
        raw_secs = split_headings[start:]
    # Keep strictly increasing section numbers 1, 2, 3... to avoid matching equations or page numbers
    secs: list[tuple[int, str, int, int]] = []
    expected = 1
    for sm in raw_secs:
        num = int(sm.group(1) or sm.group(3))
        stitle = (sm.group(2) or sm.group(4) or "").strip()
        if num == expected and not re.search(r"\b(page|fig|table|eq)\b", stitle, re.I):
            secs.append((num, stitle, sm.start(), sm.end()))
            expected += 1
    bucket_words: dict[str, int] = {b: 0 for b in SECTION_BUCKETS}
    section_details: list[dict[str, Any]] = []
    intro_cites = 0
    main_theorem_in_intro = False
    for i_s, (_, stitle, _, s_end) in enumerate(secs):
        end = secs[i_s + 1][2] if i_s + 1 < len(secs) else len(body)
        chunk = body[s_end:end]
        c_proofs = len(re.findall(r"(?m)^\s*Proof\.", chunk))
        c_thms = len(re.findall(r"(?m)^\s*(?:Theorem|Lemma|Proposition|Corollary)\s+\d+", chunk))
        bucket = classify_section_bucket(stitle, i_s, False, chunk_thm_count=c_thms, chunk_proof_count=c_proofs)
        w = count_prose_words_plain(chunk)
        bucket_words[bucket] += w
        section_details.append({"title": stitle, "bucket": bucket, "words": w})
        if bucket == "introduction" and intro_cites == 0:
            intro_cites = len(set(re.findall(r"\[(\d+)\]", chunk)))
            if re.search(r"(?m)^\s*(?:Theorem|Proposition)\s+\d+", chunk):
                main_theorem_in_intro = True

    total_body_words = sum(bucket_words.values()) or count_prose_words_plain(body)
    section_shares = {
        b: round(100.0 * bucket_words[b] / total_body_words, 2) if total_body_words > 0 else 0.0
        for b in SECTION_BUCKETS
    }

    thm_counts = {
        k: len(re.findall(rf"(?m)^\s*{k.capitalize()}\s+\d+(?:\.\d+)?", body))
        for k in CANONICAL_THM_KINDS
    }
    thm_total = sum(thm_counts.values())

    # Extract line-start Figure and Table captions
    fig_records: list[dict[str, Any]] = []
    seen_f: set[str] = set()
    for cm in re.finditer(r"(?m)^\s*(?:Figure|Fig\.|FIG\.)\s*([A-Z]?\d+(?:\.\d+)?)\s*[:.\-\u2014]?\s*([^\n]+(?:\n(?![ \t]*\n)[^\n]+){0,2})", body):
        fnum = cm.group(1)
        if fnum in seen_f:
            continue
        seen_f.add(fnum)
        cap = " ".join(cm.group(2).split())
        p_class, sec_classes = heuristic_classify_figure(cap, "", "")
        sub_hits = len(re.findall(r"\([a-f]\)", cap))
        subpanels = max(1, sub_hits) if sub_hits >= 2 else 1
        fig_records.append(
            {
                "paper_id": paper_id,
                "fig_index": len(fig_records) + 1,
                "label": f"Fig.{fnum}",
                "subpanels": subpanels,
                "markup": "pdf_only",
                "caption": cap[:400],
                "caption_words": count_prose_words_plain(cap),
                "caption_est_lines": max(1, math.ceil(len(cap) / 88.0)),
                "primary_class": p_class,
                "secondary_classes": sec_classes,
                "subpanel_classes": [p_class] * subpanels,
                "classification_source": "heuristic_pdf",
            }
        )

    tab_records: list[dict[str, Any]] = []
    seen_t: set[str] = set()
    for cm in re.finditer(r"(?m)^\s*(?:Table|TABLE)\s*([A-Z]?\d+(?:\.\d+)?)\s*[:.\-\u2014]?\s*([^\n]+(?:\n(?![ \t]*\n)[^\n]+){0,2})", body):
        tnum = cm.group(1)
        if tnum in seen_t:
            continue
        seen_t.add(tnum)
        cap = " ".join(cm.group(2).split())
        tab_records.append(
            {
                "paper_id": paper_id,
                "table_index": len(tab_records) + 1,
                "label": f"Tab.{tnum}",
                "caption": cap[:400],
                "caption_words": count_prose_words_plain(cap),
                "caption_est_lines": max(1, math.ceil(len(cap) / 88.0)),
                "primary_class": heuristic_classify_table(cap, ""),
                "classification_source": "heuristic_pdf",
            }
        )

    fig_count = len(fig_records)
    total_subpanels = sum(f["subpanels"] for f in fig_records)
    tab_count = len(tab_records)
    cap_words = [f["caption_words"] for f in fig_records] + [t["caption_words"] for t in tab_records]
    cap_lines = [f["caption_est_lines"] for f in fig_records] + [t["caption_est_lines"] for t in tab_records]
    numerics_words = bucket_words["numerical_experiments"]
    theory_words = bucket_words["theory_analysis"]

    metrics = {
        "id": paper_id,
        "title": title,
        "year": year,
        "venue": venue,
        "source_mode": "pdf",
        "documentclass": "pdf_only",
        "pages": pdf_pages,
        "total_body_words": total_body_words,
        "abstract_words": abstract_words,
        "abstract_sentences": abstract_sentences,
        "abstract_share_pct": round(100.0 * abstract_words / total_body_words, 2) if total_body_words > 0 else 0.0,
        "intro_words": bucket_words["introduction"],
        "intro_share_pct": section_shares["introduction"],
        "intro_paragraphs": 0,
        "intro_subsections": 0,
        "intro_citations": intro_cites,
        "main_theorem_in_intro": main_theorem_in_intro,
        "top_sections": len(secs),
        "subsections": 0,
        "section_words": bucket_words,
        "section_shares_pct": section_shares,
        "has_appendix": bucket_words["appendix"] > 0,
        "theorem_counts": thm_counts,
        "theorem_total": thm_total,
        "theorem_per_1k_words": round(1000.0 * thm_total / total_body_words, 2) if total_body_words > 0 else 0.0,
        "theorem_opt_titles": 0,
        "numbered_equations": 0,
        "equations_per_1k_words": 0.0,
        "total_citations": len(set(re.findall(r"\[(\d+)\]", body))),
        "intro_citation_share_pct": 0.0,
        "pure_theory": (fig_count == 0 and tab_count == 0 and numerics_words == 0),
        "theory_to_numerics_ratio": round(theory_words / numerics_words, 2) if numerics_words >= 50 else None,
        "figure_count": fig_count,
        "total_subpanels": total_subpanels,
        "avg_subpanels_per_figure": round(total_subpanels / fig_count, 2) if fig_count > 0 else 0.0,
        "multi_panel_figure_count": sum(1 for f in fig_records if f["subpanels"] > 1),
        "table_count": tab_count,
        "caption_mean_words": round(statistics.mean(cap_words), 1) if cap_words else 0.0,
        "caption_median_words": round(statistics.median(cap_words), 1) if cap_words else 0.0,
        "caption_mean_lines": round(statistics.mean(cap_lines), 2) if cap_lines else 0.0,
        "markup_counts": {"pgfplots": 0, "tikz": 0, "includegraphics": 0},
        "section_outline": section_details[:30],
    }
    return metrics, fig_records, tab_records


# ---------------------------------------------------------------------------
# Statistical aggregation & annotations
# ---------------------------------------------------------------------------

def percentile(sorted_vals: list[float], p: float) -> float:
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return float(sorted_vals[0])
    k = (len(sorted_vals) - 1) * p
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return float(sorted_vals[int(k)])
    return float(sorted_vals[f] * (c - k) + sorted_vals[c] * (k - f))


def summarize_dist(values: list[float | int]) -> dict[str, Any]:
    nums = sorted(float(v) for v in values if v is not None)
    if not nums:
        return {"n": 0, "mean": 0.0, "median": 0.0, "std": 0.0, "p25": 0.0, "p75": 0.0, "min": 0.0, "max": 0.0}
    return {
        "n": len(nums),
        "mean": round(statistics.mean(nums), 2),
        "median": round(statistics.median(nums), 2),
        "std": round(statistics.stdev(nums), 2) if len(nums) >= 2 else 0.0,
        "p25": round(percentile(nums, 0.25), 2),
        "p75": round(percentile(nums, 0.75), 2),
        "min": round(nums[0], 2),
        "max": round(nums[-1], 2),
    }


def apply_annotations(
    fig_records: list[dict[str, Any]],
    tab_records: list[dict[str, Any]],
    ann_path: Path,
) -> int:
    ann = json.loads(ann_path.read_text(encoding="utf-8"))
    fmap = {(f["paper_id"], int(f["fig_index"])): f for f in fig_records}
    tmap = {(t["paper_id"], int(t["table_index"])): t for t in tab_records}
    valid_f = {k for k, _ in FIGURE_CLASSES}
    valid_t = {k for k, _ in TABLE_CLASSES}
    applied = 0

    for item in ann.get("figures", []):
        key = (item.get("paper_id"), int(item.get("fig_index", 0)))
        if key in fmap:
            pc = item.get("primary_class", "other")
            if pc in valid_f:
                fmap[key]["primary_class"] = pc
            subs = item.get("subpanel_classes")
            if isinstance(subs, list) and subs:
                cleaned = [c if c in valid_f else "other" for c in subs]
                fmap[key]["subpanel_classes"] = cleaned
                fmap[key]["subpanels"] = len(cleaned)
            else:
                fmap[key]["subpanel_classes"] = [fmap[key]["primary_class"]] * fmap[key]["subpanels"]
            if "has_slope_triangle" in item:
                fmap[key]["has_slope_triangle"] = bool(item["has_slope_triangle"])
            if "visual_notes" in item:
                fmap[key]["visual_notes"] = str(item["visual_notes"])
            fmap[key]["classification_source"] = "visual_verified"
            applied += 1

    for item in ann.get("tables", []):
        key = (item.get("paper_id"), int(item.get("table_index", 0)))
        if key in tmap:
            pc = item.get("primary_class", "other")
            if pc in valid_t:
                tmap[key]["primary_class"] = pc
            tmap[key]["classification_source"] = "visual_verified"
            applied += 1

    return applied


def update_panel_counts(papers: list[dict[str, Any]], figures: list[dict[str, Any]]) -> None:
    """Keep per-paper totals and distributions in sync with visual corrections."""
    panels: dict[str, list[int]] = {}
    for fig in figures:
        panels.setdefault(fig["paper_id"], []).append(fig["subpanels"])
    for paper in papers:
        counts = panels.get(paper["id"], [])
        paper["total_subpanels"] = sum(counts)
        paper["multi_panel_figure_count"] = sum(n > 1 for n in counts)
        paper["avg_subpanels_per_figure"] = round(sum(counts) / len(counts), 2) if counts else 0.0


def aggregate_corpus(
    papers: list[dict[str, Any]],
    fig_records: list[dict[str, Any]],
    tab_records: list[dict[str, Any]],
) -> dict[str, Any]:
    n = len(papers)
    tex_n = sum(1 for p in papers if p["source_mode"] == "tex")

    # Core distributions
    dists = {
        "pages": summarize_dist([p["pages"] for p in papers if p["pages"] > 0]),
        "total_body_words": summarize_dist([p["total_body_words"] for p in papers]),
        "abstract_words": summarize_dist([p["abstract_words"] for p in papers if p["abstract_words"] > 0]),
        "abstract_sentences": summarize_dist([p["abstract_sentences"] for p in papers if p["abstract_sentences"] > 0]),
        "intro_words": summarize_dist([p["intro_words"] for p in papers if p["intro_words"] > 0]),
        "intro_share_pct": summarize_dist([p["intro_share_pct"] for p in papers if p["intro_words"] > 0]),
        "intro_citations": summarize_dist([p["intro_citations"] for p in papers if p["intro_words"] > 0]),
        "top_sections": summarize_dist([p["top_sections"] for p in papers if p["top_sections"] > 0]),
        "theorem_total": summarize_dist([p["theorem_total"] for p in papers]),
        "theorem_per_1k_words": summarize_dist([p["theorem_per_1k_words"] for p in papers]),
        "numbered_equations": summarize_dist([p["numbered_equations"] for p in papers if p["source_mode"] == "tex"]),
        "total_citations": summarize_dist([p["total_citations"] for p in papers if p["total_citations"] > 0]),
        "theory_to_numerics_ratio": summarize_dist(
            [p["theory_to_numerics_ratio"] for p in papers if p["theory_to_numerics_ratio"] is not None]
        ),
        "figure_count": summarize_dist([p["figure_count"] for p in papers]),
        "figure_count_nonzero": summarize_dist([p["figure_count"] for p in papers if p["figure_count"] > 0]),
        "avg_subpanels_per_figure": summarize_dist([p["avg_subpanels_per_figure"] for p in papers if p["figure_count"] > 0]),
        "table_count": summarize_dist([p["table_count"] for p in papers]),
        "caption_mean_words": summarize_dist([p["caption_mean_words"] for p in papers if p["caption_mean_words"] > 0]),
        "caption_mean_lines": summarize_dist([p["caption_mean_lines"] for p in papers if p["caption_mean_lines"] > 0]),
    }

    section_word_dists = {
        b: summarize_dist([p["section_words"][b] for p in papers]) for b in SECTION_BUCKETS
    }
    section_share_dists = {
        b: summarize_dist([p["section_shares_pct"][b] for p in papers]) for b in SECTION_BUCKETS
    }
    thm_kind_dists = {
        k: summarize_dist([p["theorem_counts"][k] for p in papers]) for k in CANONICAL_THM_KINDS
    }

    # Figure-type & subpanel-type proportions
    total_figs = len(fig_records)
    total_subs = sum(len(f.get("subpanel_classes") or [f["primary_class"]]) for f in fig_records)
    fig_type_counts = {k: 0 for k, _ in FIGURE_CLASSES}
    sub_type_counts = {k: 0 for k, _ in FIGURE_CLASSES}
    verified_figs = 0
    for f in fig_records:
        pc = f["primary_class"] if f["primary_class"] in fig_type_counts else "other"
        fig_type_counts[pc] += 1
        for sc in (f.get("subpanel_classes") or [pc]):
            sc_clean = sc if sc in sub_type_counts else "other"
            sub_type_counts[sc_clean] += 1
        if f.get("classification_source") == "visual_verified":
            verified_figs += 1

    fig_type_breakdown = {
        k: {
            "label": lbl,
            "figure_count": fig_type_counts[k],
            "figure_share_pct": round(100.0 * fig_type_counts[k] / total_figs, 2) if total_figs > 0 else 0.0,
            "subpanel_count": sub_type_counts[k],
            "subpanel_share_pct": round(100.0 * sub_type_counts[k] / total_subs, 2) if total_subs > 0 else 0.0,
        }
        for k, lbl in FIGURE_CLASSES
    }

    # Table-type proportions
    total_tabs = len(tab_records)
    tab_type_counts = {k: 0 for k, _ in TABLE_CLASSES}
    for t in tab_records:
        pc = t["primary_class"] if t["primary_class"] in tab_type_counts else "other"
        tab_type_counts[pc] += 1
    tab_type_breakdown = {
        k: {
            "label": lbl,
            "table_count": tab_type_counts[k],
            "table_share_pct": round(100.0 * tab_type_counts[k] / total_tabs, 2) if total_tabs > 0 else 0.0,
        }
        for k, lbl in TABLE_CLASSES
    }

    # Markup telemetry
    markup_tot = {"pgfplots": 0, "tikz": 0, "includegraphics": 0}
    for p in papers:
        for mk in markup_tot:
            markup_tot[mk] += p["markup_counts"].get(mk, 0)

    rates = {
        "tex_source_pct": round(100.0 * tex_n / n, 1) if n else 0.0,
        "pure_theory_pct": round(100.0 * sum(1 for p in papers if p["pure_theory"]) / n, 1) if n else 0.0,
        "zero_figure_pct": round(100.0 * sum(1 for p in papers if p["figure_count"] == 0) / n, 1) if n else 0.0,
        "has_appendix_pct": round(100.0 * sum(1 for p in papers if p["has_appendix"]) / n, 1) if n else 0.0,
        "main_theorem_in_intro_pct": round(100.0 * sum(1 for p in papers if p["main_theorem_in_intro"]) / n, 1) if n else 0.0,
        "multi_panel_figure_pct": round(100.0 * sum(1 for f in fig_records if f["subpanels"] > 1) / total_figs, 1) if total_figs else 0.0,
        "visually_verified_figure_pct": round(100.0 * verified_figs / total_figs, 1) if total_figs else 0.0,
    }

    return {
        "paper_count": n,
        "tex_count": tex_n,
        "pdf_only_count": n - tex_n,
        "total_figures": total_figs,
        "total_subpanels": total_subs,
        "total_tables": total_tabs,
        "rates": rates,
        "distributions": dists,
        "section_word_distributions": section_word_dists,
        "section_share_distributions": section_share_dists,
        "theorem_kind_distributions": thm_kind_dists,
        "figure_type_breakdown": fig_type_breakdown,
        "table_type_breakdown": tab_type_breakdown,
        "figure_markup_totals": markup_tot,
    }


def evaluate_band(val: float | None, dist: dict[str, Any]) -> str:
    if val is None or dist.get("n", 0) == 0:
        return "N/A"
    p25, p75 = dist["p25"], dist["p75"]
    if val < p25:
        return "BELOW_IQR"
    if val > p75:
        return "ABOVE_IQR"
    return "IN_IQR"


# ---------------------------------------------------------------------------
# Markdown report generation
# ---------------------------------------------------------------------------

def fmt_dist(d: dict[str, Any], unit: str = "") -> str:
    if d.get("n", 0) == 0:
        return "-"
    u = f" {unit}" if unit else ""
    return f"mean **{d['mean']}{u}** | median **{d['median']}{u}** | IQR [{d['p25']}, {d['p75']}] | range [{d['min']}, {d['max']}]"


def render_quant_markdown(
    title: str,
    agg: dict[str, Any],
    papers: list[dict[str, Any]],
    baseline: dict[str, Any] | None = None,
    target_metrics: dict[str, Any] | None = None,
    target_figs: list[dict[str, Any]] | None = None,
) -> str:
    d = agg["distributions"]
    r = agg["rates"]
    lines = [
        f"# Quantitative Literature Profile: {title}",
        "",
        f"- **Cohort size**: {agg['paper_count']} papers (`tex={agg['tex_count']}`, `pdf_only={agg['pdf_only_count']}`)",
        f"- **Total visual assets**: {agg['total_figures']} figures ({agg['total_subpanels']} subpanels; {r['multi_panel_figure_pct']}% multi-panel) and {agg['total_tables']} tables",
        f"- **Figure classification provenance**: {r['visually_verified_figure_pct']}% visually verified (`visual_verified`), remainder LaTeX/caption heuristic",
        f"- **Structural prevalence**: Pure-theory (0 figs/tabs/numerics) = **{r['pure_theory_pct']}%** | Zero-figure papers = **{r['zero_figure_pct']}%** | Main Theorem previewed in Intro = **{r['main_theorem_in_intro_pct']}%** | Appendix present = **{r['has_appendix_pct']}%**",
        "",
        "## 1. Core Quantitative Benchmarks (Mean / Median / IQR P25–P75 / Range)",
        "",
        "| Metric | Mean | Median | IQR (P25–P75) | Min–Max |",
        "| :--- | ---: | ---: | :---: | :---: |",
    ]

    core_rows = [
        ("Total Body Words (prose)", d["total_body_words"]),
        ("PDF Pages", d["pages"]),
        ("Abstract Words", d["abstract_words"]),
        ("Abstract Sentences", d["abstract_sentences"]),
        ("Introduction Words", d["intro_words"]),
        ("Introduction Share (%)", d["intro_share_pct"]),
        ("Introduction Citations", d["intro_citations"]),
        ("Top-Level Sections", d["top_sections"]),
        ("Theorem-Like Statements / Paper", d["theorem_total"]),
        ("Theorem Density (per 1k words)", d["theorem_per_1k_words"]),
        ("Numbered Display Equations", d["numbered_equations"]),
        ("Total Unique Citations", d["total_citations"]),
        ("Theory / Numerics Word Ratio", d["theory_to_numerics_ratio"]),
        ("Figures / Paper (all papers)", d["figure_count"]),
        ("Figures / Paper (papers w/ figs > 0)", d["figure_count_nonzero"]),
        ("Subpanels / Figure", d["avg_subpanels_per_figure"]),
        ("Tables / Paper", d["table_count"]),
        ("Caption Length (words)", d["caption_mean_words"]),
        ("Caption Est. Print Lines (~88 ch/line)", d["caption_mean_lines"]),
    ]
    for lbl, stat in core_rows:
        if stat["n"] == 0:
            continue
        lines.append(
            f"| {lbl} | {stat['mean']} | **{stat['median']}** | [{stat['p25']}, {stat['p75']}] | [{stat['min']}, {stat['max']}] |"
        )

    lines += [
        "",
        "## 2. Section-by-Section Word Budget & Share (%)",
        "",
        "| Section Functional Bucket | Mean Words | Median Words | Mean Share (%) | Median Share (%) | IQR Share (%) |",
        "| :--- | ---: | ---: | ---: | ---: | :---: |",
    ]
    for b in SECTION_BUCKETS:
        wd = agg["section_word_distributions"][b]
        sd = agg["section_share_distributions"][b]
        lines.append(
            f"| {SECTION_LABELS[b]} | {wd['mean']} | {wd['median']} | {sd['mean']}% | **{sd['median']}%** | [{sd['p25']}%, {sd['p75']}%] |"
        )

    lines += [
        "",
        "## 3. Mathematical Apparatus Breakdown (Per Paper)",
        "",
        "| Environment | Mean | Median | IQR (P25–P75) | Max |",
        "| :--- | ---: | ---: | :---: | ---: |",
    ]
    for k in CANONICAL_THM_KINDS:
        kd = agg["theorem_kind_distributions"][k]
        lines.append(f"| `{k}` | {kd['mean']} | {kd['median']} | [{kd['p25']}, {kd['p75']}] | {kd['max']} |")

    lines += [
        "",
        "## 4. Figure-Type Taxonomy & Proportions (7 Classes)",
        "",
        "| Figure Type | Figures (Count) | Figure Share (%) | Subpanels (Count) | Subpanel Share (%) |",
        "| :--- | ---: | ---: | ---: | ---: |",
    ]
    for k, _ in FIGURE_CLASSES:
        fb = agg["figure_type_breakdown"][k]
        lines.append(
            f"| {fb['label']} (`{k}`) | {fb['figure_count']} | **{fb['figure_share_pct']}%** | {fb['subpanel_count']} | {fb['subpanel_share_pct']}% |"
        )

    mk = agg["figure_markup_totals"]
    mk_sum = sum(mk.values()) or 1
    lines += [
        "",
        f"- **LaTeX Figure Markup Split**: `includegraphics` = {mk['includegraphics']} ({round(100*mk['includegraphics']/mk_sum,1)}%), `pgfplots` = {mk['pgfplots']} ({round(100*mk['pgfplots']/mk_sum,1)}%), `tikz` = {mk['tikz']} ({round(100*mk['tikz']/mk_sum,1)}%).",
        "",
        "## 5. Table-Type Proportions (3 Classes)",
        "",
        "| Table Type | Tables (Count) | Table Share (%) |",
        "| :--- | ---: | ---: |",
    ]
    for k, _ in TABLE_CLASSES:
        tb = agg["table_type_breakdown"][k]
        lines.append(f"| {tb['label']} (`{k}`) | {tb['table_count']} | **{tb['table_share_pct']}%** |")

    # Optional Subfield vs Journal-Wide Baseline Comparison
    if baseline is not None:
        b_agg = baseline.get("aggregate", baseline)
        bd = b_agg.get("distributions", {})
        bfig = b_agg.get("figure_type_breakdown", {})
        lines += [
            "",
            "## 6. Subfield Cohort vs. Journal-Wide Baseline Delta",
            "",
            "| Metric | Subfield Median (Mean) | Journal Baseline Median (Mean) | Delta (Median) |",
            "| :--- | :---: | :---: | ---: |",
        ]
        for key, lbl in [
            ("abstract_words", "Abstract Words"),
            ("intro_words", "Introduction Words"),
            ("intro_share_pct", "Introduction Share (%)"),
            ("total_body_words", "Total Body Words"),
            ("theorem_total", "Theorem-Like Statements"),
            ("figure_count", "Figures / Paper"),
            ("avg_subpanels_per_figure", "Subpanels / Figure"),
            ("table_count", "Tables / Paper"),
            ("caption_mean_words", "Caption Words"),
        ]:
            if d.get(key, {}).get("n", 0) and bd.get(key, {}).get("n", 0):
                delta = round(d[key]["median"] - bd[key]["median"], 2)
                lines.append(
                    f"| {lbl} | **{d[key]['median']}** ({d[key]['mean']}) | {bd[key]['median']} ({bd[key]['mean']}) | {delta:+.2f} |"
                )
        lines += [
            "",
            "### Figure-Type Share Shift (Subfield vs. Journal Baseline)",
            "",
            "| Figure Type | Subfield Share (%) | Journal Baseline (%) | Shift (pp) |",
            "| :--- | ---: | ---: | ---: |",
        ]
        for k, lbl in FIGURE_CLASSES:
            s_pct = agg["figure_type_breakdown"][k]["figure_share_pct"]
            b_pct = bfig.get(k, {}).get("figure_share_pct", 0.0)
            lines.append(f"| {lbl} | {s_pct}% | {b_pct}% | {s_pct - b_pct:+.1f} pp |")

    # Optional Target Manuscript Quantitative Deviation Audit
    if target_metrics is not None:
        sec_num = 7 if baseline is not None else 6
        lines += [
            "",
            f"## {sec_num}. Target Manuscript Quantitative Deviation Audit",
            "",
            f"- **Target manuscript**: `{target_metrics['title']}` (`{target_metrics['total_body_words']}` prose words, `{target_metrics['figure_count']}` figures, `{target_metrics['table_count']}` tables)",
            "- **Anti-Dogmatism Guardrail**: `BELOW_IQR` / `ABOVE_IQR` flags highlight structural deviations from typical accepted papers; adjust only when mathematically and expositorily warranted (never pad prose or force synthetic plots into pure-theory papers).",
            "",
            "| Metric | Your Draft | Benchmark Median | Benchmark IQR (P25–P75) | Status |",
            "| :--- | ---: | ---: | :---: | :---: |",
        ]
        audit_pairs = [
            ("Abstract Words", target_metrics["abstract_words"], d["abstract_words"]),
            ("Introduction Words", target_metrics["intro_words"], d["intro_words"]),
            ("Introduction Share (%)", target_metrics["intro_share_pct"], d["intro_share_pct"]),
            ("Total Body Words", target_metrics["total_body_words"], d["total_body_words"]),
            ("Top-Level Sections", target_metrics["top_sections"], d["top_sections"]),
            ("Theorem-Like Statements", target_metrics["theorem_total"], d["theorem_total"]),
            ("Theory / Numerics Ratio", target_metrics["theory_to_numerics_ratio"], d["theory_to_numerics_ratio"]),
            ("Figures / Paper", target_metrics["figure_count"], d["figure_count"]),
            ("Subpanels / Figure", target_metrics["avg_subpanels_per_figure"] if target_metrics["figure_count"] else None, d["avg_subpanels_per_figure"]),
            ("Tables / Paper", target_metrics["table_count"], d["table_count"]),
            ("Caption Mean Words", target_metrics["caption_mean_words"] or None, d["caption_mean_words"]),
        ]
        for lbl, val, dist in audit_pairs:
            status = evaluate_band(val, dist)
            v_str = "-" if val is None else str(val)
            lines.append(
                f"| {lbl} | **{v_str}** | {dist['median']} | [{dist['p25']}, {dist['p75']}] | `{status}` |"
            )
        if target_figs:
            tf_tot = len(target_figs)
            lines += [
                "",
                "### Target Manuscript Figure-Type Mix vs. Benchmark",
                "",
                "| Figure Type | Your Draft (%) | Benchmark (%) |",
                "| :--- | ---: | ---: |",
            ]
            for k, lbl in FIGURE_CLASSES:
                tc = sum(1 for f in target_figs if f["primary_class"] == k)
                t_pct = round(100.0 * tc / tf_tot, 1) if tf_tot else 0.0
                b_pct = agg["figure_type_breakdown"][k]["figure_share_pct"]
                if tc > 0 or b_pct > 0:
                    lines.append(f"| {lbl} | {t_pct}% ({tc}) | {b_pct}% |")

    # Per-paper table
    last_sec = 8 if (baseline is not None and target_metrics is not None) else (7 if (baseline is not None or target_metrics is not None) else 6)
    lines += [
        "",
        f"## {last_sec}. Per-Paper Quantitative Breakdown",
        "",
        "| ID | Year | Mode | Body Words | Abstract (w) | Intro (w / %) | Thms | Figs (Subpanels) | Tabs | Cap (w) | Title |",
        "| :--- | ---: | :---: | ---: | ---: | :---: | ---: | :---: | ---: | ---: | :--- |",
    ]
    for p in papers:
        tshort = (p["title"] or p["id"]).replace("|", "/")
        if len(tshort) > 52:
            tshort = tshort[:49] + "..."
        lines.append(
            f"| `{p['id']}` | {p['year'] or '-'} | `{p['source_mode']}` | {p['total_body_words']} | "
            f"{p['abstract_words']} | {p['intro_words']} ({p['intro_share_pct']}%) | {p['theorem_total']} | "
            f"{p['figure_count']} ({p['total_subpanels']}) | {p['table_count']} | {p['caption_mean_words']} | {tshort} |"
        )

    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Compute 4-layer quantitative literature profiles for computational math corpora.")
    ap.add_argument("--corpus", required=True, help="Prepared corpus directory containing manifest.json")
    ap.add_argument("--title", default="", help="Report title (defaults to corpus folder name)")
    ap.add_argument("--annotations", help="Optional JSON file with visually verified figure/table classifications")
    ap.add_argument("--baseline", help="Optional Tier-1 journal baseline quant_metrics.json for delta comparison")
    ap.add_argument("--manuscript", help="Optional target user .tex manuscript (or directory) for deviation audit")
    ap.add_argument("--out-dir", help="Output directory (defaults to --corpus)")
    args = ap.parse_args()

    corpus_dir = Path(args.corpus).expanduser().resolve()
    manifest_path = corpus_dir / "manifest.json"
    if not manifest_path.exists():
        print(f"[error] manifest.json not found in {corpus_dir}", file=sys.stderr)
        return 2

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir).expanduser().resolve() if args.out_dir else corpus_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    papers_out: list[dict[str, Any]] = []
    all_figs: list[dict[str, Any]] = []
    all_tabs: list[dict[str, Any]] = []

    for rec in manifest.get("papers", []):
        pid = rec.get("id", "P?")
        meta = rec.get("meta") or {}
        title = meta.get("title") or pid
        pub_year = rec.get("pub_year")
        if not pub_year and meta.get("published"):
            try:
                pub_year = int(str(meta["published"])[:4])
            except ValueError:
                pub_year = None
        venue = meta.get("journal_ref") or meta.get("comment") or ""
        pdir = corpus_dir / rec["dir"]
        pdf_pages = int((rec.get("pdf_stats") or {}).get("pages") or 0)
        tex_dir = pdir / "tex_src"
        text_file = pdir / "text.txt"

        try:
            if tex_dir.exists() and any(tex_dir.rglob("*.tex")):
                pm, figs, tabs = profile_tex_paper(
                    pid, title, pub_year, venue, tex_dir,
                    pdf_pages=pdf_pages,
                    fallback_abstract=meta.get("summary", ""),
                )
            elif text_file.exists():
                pm, figs, tabs = profile_pdf_text_paper(pid, title, pub_year, venue, text_file, pdf_pages=pdf_pages)
            else:
                print(f"[warn] Skipping {pid}: neither tex_src nor text.txt found.", file=sys.stderr)
                continue
            papers_out.append(pm)
            all_figs.extend(figs)
            all_tabs.extend(tabs)
        except Exception as exc:
            print(f"[warn] Failed to profile {pid}: {exc}", file=sys.stderr)

    if not papers_out:
        print("[error] No papers could be profiled.", file=sys.stderr)
        return 1

    ann_applied = 0
    if args.annotations:
        ann_path = Path(args.annotations).expanduser().resolve()
        if ann_path.exists():
            ann_applied = apply_annotations(all_figs, all_tabs, ann_path)
            update_panel_counts(papers_out, all_figs)
            print(f"[info] Applied {ann_applied} visually verified annotations from {ann_path}", file=sys.stderr)

    agg = aggregate_corpus(papers_out, all_figs, all_tabs)

    baseline_data = None
    if args.baseline:
        bp = Path(args.baseline).expanduser().resolve()
        if bp.exists():
            baseline_data = json.loads(bp.read_text(encoding="utf-8"))

    target_metrics = None
    target_figs = None
    if args.manuscript:
        mp = Path(args.manuscript).expanduser().resolve()
        if mp.exists():
            target_metrics, target_figs, _ = profile_tex_paper(
                "DRAFT", mp.name, None, "Target Draft", mp
            )

    report_title = args.title or corpus_dir.parent.name
    md = render_quant_markdown(
        report_title,
        agg,
        papers_out,
        baseline=baseline_data,
        target_metrics=target_metrics,
        target_figs=target_figs,
    )

    (out_dir / "QUANT_PROFILE.md").write_text(md, encoding="utf-8")
    (out_dir / "quant_metrics.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "title": report_title,
                "annotations_applied": ann_applied,
                "aggregate": agg,
                "papers": papers_out,
                "target_manuscript": target_metrics,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    (out_dir / "fig_inventory.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "figure_classes": [k for k, _ in FIGURE_CLASSES],
                "table_classes": [k for k, _ in TABLE_CLASSES],
                "figures": all_figs,
                "tables": all_tabs,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    print(
        f"Quantitative profile written for {len(papers_out)} papers "
        f"({agg['total_figures']} figs, {agg['total_subpanels']} subpanels, {agg['total_tables']} tabs)."
    )
    print(f"Markdown:  {out_dir / 'QUANT_PROFILE.md'}")
    print(f"Metrics:   {out_dir / 'quant_metrics.json'}")
    print(f"Inventory: {out_dir / 'fig_inventory.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
