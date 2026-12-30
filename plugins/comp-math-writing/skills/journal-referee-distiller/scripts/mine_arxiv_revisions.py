#!/usr/bin/env python3
"""Mine multi-version (v1 -> vN) arXiv papers published in a target journal and
compute LaTeX-aware semantic revision diffs to reverse-engineer referee criteria.

Features:
  - Journal presets (SINUM, SIAP, SISC, SIIMS, IP/Inverse Problems, MCOMP, NM, JCP)
    plus custom journal queries and year-window filtering.
  - Strict acceptance filtering (requires published journal_ref or accepted/to-appear
    comment; excludes submitted-only drafts and short pre-review typo updates).
  - Downloads both v1 and vN e-print TeX sources (with PDF/pdftotext fallback).
  - Extracts semantic diffs across Abstract, Section outline, Assumptions/Lemmas/
    Propositions/Theorems/Corollaries/Remarks, Introduction/Conclusion hunks,
    Numerical Experiments, Figures/Tables/Captions, and newly added Citations.
  - Filters out cosmetic/banner-only updates (COSMETIC_ONLY) so downstream AGY +
    Codex distillation focuses on genuine referee-driven revisions.
"""

from __future__ import annotations

import argparse
import datetime as dt
import difflib
import gzip
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

USER_AGENT = "comp-math-writing-referee-distiller/1.2 (mailto:research@local)"
ATOM_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}

JOURNAL_PRESETS: dict[str, dict[str, Any]] = {
    "siap": {
        "display": "SIAM Journal on Applied Mathematics (SIAP)",
        "queries": [
            'jr:"SIAM J. Appl. Math."',
            'jr:"SIAM Journal on Applied Mathematics"',
            'co:"SIAM Journal on Applied Mathematics"',
            'co:"SIAM J. Appl. Math."',
            'co:"SIAP"',
        ],
        "match_regex": r"\b(?:SIAM\s+J(?:ournal)?\.?\s+(?:(?:on|of)\s+)?Appl(?:ied)?\.?\s+Math(?:ematics)?\b|SIAP\b)",
    },
    "sinum": {
        "display": "SIAM Journal on Numerical Analysis (SINUM)",
        "queries": [
            'jr:"SIAM J. Numer. Anal."',
            'jr:"SIAM Journal on Numerical Analysis"',
            'jr:"SIAM Journal of Numerical Analysis"',
            'cat:math.NA AND co:"SINUM"',
            'cat:math.NA AND co:"SIAM J. Numer. Anal."',
            'cat:math.NA AND co:"SIAM Journal on Numerical Analysis"',
        ],
        "match_regex": r"(?:SIAM\s+J(?:ournal)?\.?\s+(?:(?:on|of)\s+)?Numer(?:ical)?\.?\s+Anal(?:ysis)?\.?|\bSINUM\b)",
    },
    "sisc": {
        "display": "SIAM Journal on Scientific Computing (SISC)",
        "queries": [
            'jr:"SIAM J. Sci. Comput."',
            'jr:"SIAM Journal on Scientific Computing"',
            'cat:math.NA AND co:"SISC"',
            'cat:math.NA AND co:"SIAM J. Sci. Comput."',
        ],
        "match_regex": r"(?:SIAM\s+J(?:ournal)?\.?\s+(?:(?:on|of)\s+)?Sci(?:entific)?\.?\s+Comput(?:ing)?\.?|\bSISC\b)",
    },
    "siims": {
        "display": "SIAM Journal on Imaging Sciences (SIIMS)",
        "queries": [
            'jr:"SIAM J. Imaging Sci."',
            'jr:"SIAM Journal on Imaging Sciences"',
            'co:"SIAM J. Imaging Sci."',
            'co:"SIIMS"',
        ],
        "match_regex": r"(?:SIAM\s+J(?:ournal)?\.?\s+(?:(?:on|of)\s+)?Imaging\s+Sci(?:ences)?\.?|\bSIIMS\b)",
    },
    "ip": {
        "display": "Inverse Problems (IOP)",
        "queries": [
            'jr:"Inverse Problems"',
            'cat:math.NA AND co:"Inverse Problems"',
            'cat:math.AP AND co:"Inverse Problems"',
        ],
        "match_regex": (
            r"(?:^|\b(?:in|by|at|to|journal)\s+)[\s\"'“]*"
            r"Inverse\s+Probl(?:ems)?\b"
            r"(?![\s.,:-]*(?:&|(?:and|in|Imaging|Sci|Letters|Journal)\b))"
        ),
    },
    "mcomp": {
        "display": "Mathematics of Computation (Math. Comp.)",
        "queries": [
            'cat:math.NA AND jr:"Math. Comp."',
            'cat:math.NA AND jr:"Mathematics of Computation"',
            'cat:math.NA AND co:"Math. Comp."',
            'cat:math.NA AND co:"Mathematics of Computation"',
        ],
        "match_regex": (
            r"(?<!Appl\.\s)(?<!Appl\s)(?<!Applied\s)\b(?:Mathematics\s+of\s+Computation|Math\.?\s+Comp)\b"
            r"(?!\.?\s+(?:Simul\w*|Modell?ing|Sci\w*|Appl\w*)\b)"
        ),
    },
    "nm": {
        "display": "Numerische Mathematik",
        "queries": [
            'jr:"Numer. Math."',
            'jr:"Numerische Mathematik"',
            'cat:math.NA AND co:"Numerische Mathematik"',
        ],
        "match_regex": r"(?:Numer(?:ische)?\.?\s+Math(?:ematik)?\.?)",
    },
    "jcp": {
        "display": "Journal of Computational Physics (JCP)",
        "queries": [
            'jr:"J. Comput. Phys."',
            'jr:"Journal of Computational Physics"',
            'cat:math.NA AND co:"Journal of Computational Physics"',
        ],
        "match_regex": (
            r"\bJ(?:ournal)?\.?\s+(?:of\s+)?Comp(?:ut(?:ational)?)?\.?\s+Phys(?:ics)?\b"
            r"(?!\.?\s*(?:[:–—-]\s*)?(?:X|Letters)\b)"
        ),
    },
}

THM_ENVS = (
    "assumption",
    "definition",
    "lemma",
    "proposition",
    "theorem",
    "corollary",
    "remark",
    "algorithm",
)


def http_get(url: str, timeout: int = 35, retries: int = 2) -> bytes:
    last_exc: Exception | None = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(1.5 * (attempt + 1))
    assert last_exc is not None
    raise last_exc


def strip_tex_comments(raw: str) -> str:
    return re.sub(
        r"(?<!\\)(?:\\\\)*%[^\n]*",
        lambda m: m.group(0)[: m.group(0).index("%")],
        raw,
    )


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


def normalize_base_id(raw: str) -> tuple[str, int | None]:
    s = raw.strip()
    s = re.sub(r"^https?://(?:export\.)?arxiv\.org/(?:abs|pdf|e-print)/", "", s, flags=re.I)
    s = re.sub(r"^arXiv:", "", s, flags=re.I)
    s = re.sub(r"\.pdf$", "", s, flags=re.I)
    m = re.match(r"^(.+)v(\d+)$", s)
    if m:
        return m.group(1), int(m.group(2))
    return s, None


def parse_feed(xml_bytes: bytes) -> list[dict[str, Any]]:
    root = ET.fromstring(xml_bytes)
    out: list[dict[str, Any]] = []
    for e in root.findall("atom:entry", ATOM_NS):
        id_url = (e.findtext("atom:id", "", ATOM_NS) or "").strip()
        base, ver = normalize_base_id(id_url)
        if not base or ver is None:
            continue
        title = " ".join((e.findtext("atom:title", "", ATOM_NS) or "").split())
        summary = " ".join((e.findtext("atom:summary", "", ATOM_NS) or "").split())
        published = (e.findtext("atom:published", "", ATOM_NS) or "")[:10]
        updated = (e.findtext("atom:updated", "", ATOM_NS) or "")[:10]
        jr = " ".join((e.findtext("arxiv:journal_ref", "", ATOM_NS) or "").split())
        co = " ".join((e.findtext("arxiv:comment", "", ATOM_NS) or "").split())
        doi = (e.findtext("arxiv:doi", "", ATOM_NS) or "").strip()
        authors = [
            " ".join((a.findtext("atom:name", "", ATOM_NS) or "").split())
            for a in e.findall("atom:author", ATOM_NS)
        ]
        prim = e.find("arxiv:primary_category", ATOM_NS)
        pcat = prim.attrib.get("term", "") if prim is not None else ""
        cats = [c.attrib.get("term", "") for c in e.findall("atom:category", ATOM_NS)]
        out.append(
            {
                "base_id": base,
                "latest_version": ver,
                "latest_id": f"{base}v{ver}",
                "v1_id": f"{base}v1",
                "title": title,
                "authors": authors,
                "published": published,
                "updated": updated,
                "journal_ref": jr,
                "comment": co,
                "doi": doi,
                "primary_category": pcat,
                "categories": cats,
                "summary": summary,
            }
        )
    return out


def extract_pub_year(entry: dict[str, Any]) -> int | None:
    for field in (entry.get("journal_ref") or "", entry.get("comment") or ""):
        if not field:
            continue
        paren_yrs = [int(y) for y in re.findall(r"\(\s*(20[1-3]\d)\s*\)", field)]
        if paren_yrs:
            return max(paren_yrs)
        cleaned = re.sub(r"(?:pp?\.?\s*|:\s*)?\b\d{3,4}\s*[-–—]{1,2}\s*\d{3,4}\b", " ", field)
        yrs = [int(y) for y in re.findall(r"\b(20[1-3]\d)\b", cleaned)]
        if yrs:
            return max(yrs)
    upd = entry.get("updated") or ""
    if len(upd) >= 4 and upd[:4].isdigit():
        return int(upd[:4])
    return None


def is_confirmed_venue_paper(entry: dict[str, Any], match_re: re.Pattern[str]) -> bool:
    # The title is also a common research topic. Require venue context and
    # reject DOI conflicts, including Inverse Problems and Imaging.
    if match_re.pattern == JOURNAL_PRESETS["ip"]["match_regex"]:
        doi = (entry.get("doi") or "").strip().lower()
        if doi and not re.match(r"^(?:https?://(?:dx\.)?doi\.org/)?10\.1088/(?:1361-6420|0266-5611)/", doi):
            return False
    # The Physics: X companion journal and Chemical Physics also occur in searches.
    if match_re.pattern == JOURNAL_PRESETS["jcp"]["match_regex"]:
        doi = (entry.get("doi") or "").strip().lower()
        if doi and not re.match(
            r"^(?:https?://(?:dx\.)?doi\.org/)?"
            r"(?:10\.1016/(?:j\.jcp\.|0021-9991\()|10\.1006/jcph\.)", doi,
        ):
            return False
    jr = entry.get("journal_ref") or ""
    co = entry.get("comment") or ""
    if jr and match_re.search(jr):
        # Reject rare cases where someone put "submitted to ..." inside journal_ref
        if re.search(r"\b(submitted|under review|in preparation)\b", jr, re.I):
            return False
        return True
    if co and match_re.search(co):
        if re.search(r"\b(accepted|to appear|published|forthcoming|in press|final version|author'?s accepted)\b", co, re.I):
            if not re.search(r"\b(submitted to|under review)\b", co, re.I):
                return True
    return False


def days_between(d1: str, d2: str) -> int:
    try:
        a = dt.date.fromisoformat(d1[:10])
        b = dt.date.fromisoformat(d2[:10])
        return (b - a).days
    except Exception:
        return 0


def discover_candidates(
    queries: list[str],
    match_re: re.Pattern[str],
    year_min: int,
    year_max: int,
    min_span_days: int,
    per_query: int = 80,
) -> list[dict[str, Any]]:
    seen: dict[str, dict[str, Any]] = {}
    for q in queries:
        params = urllib.parse.urlencode(
            {
                "search_query": q,
                "start": 0,
                "max_results": per_query,
                "sortBy": "lastUpdatedDate",
                "sortOrder": "descending",
            }
        )
        url = f"https://export.arxiv.org/api/query?{params}"
        try:
            xml_bytes = http_get(url, timeout=35)
            for item in parse_feed(xml_bytes):
                base = item["base_id"]
                if base not in seen or item["latest_version"] > seen[base]["latest_version"]:
                    seen[base] = item
        except Exception as exc:
            print(f"[warn] query failed `{q}`: {exc}", file=sys.stderr)
        time.sleep(0.5)

    filtered: list[dict[str, Any]] = []
    for item in seen.values():
        if item["latest_version"] < 2:
            continue
        if not is_confirmed_venue_paper(item, match_re):
            continue
        pub_year = extract_pub_year(item)
        if pub_year is None or not (year_min <= pub_year <= year_max):
            continue
        span = days_between(item["published"], item["updated"])
        if span < min_span_days:
            continue
        item["pub_year"] = pub_year
        item["span_days"] = span
        filtered.append(item)

    # Sort: prefer higher version count, healthy revision span (120-700 days), and recent years
    def rank_key(it: dict[str, Any]) -> tuple[int, int, int]:
        v_bonus = min(it["latest_version"], 4)
        span_ok = 1 if 120 <= it["span_days"] <= 900 else 0
        return (it["pub_year"], span_ok, v_bonus)

    filtered.sort(key=rank_key, reverse=True)
    return filtered


def select_diverse_cohort(candidates: list[dict[str, Any]], max_papers: int) -> list[dict[str, Any]]:
    """Stratify across publication years and avoid repeating first-author clusters."""
    by_year: dict[int, list[dict[str, Any]]] = {}
    for c in candidates:
        by_year.setdefault(c["pub_year"], []).append(c)

    years = sorted(by_year.keys(), reverse=True)
    selected: list[dict[str, Any]] = []
    seen_author_surnames: set[str] = set()
    idx_map = {y: 0 for y in years}

    # First pass: avoid overlapping author clusters across years
    while len(selected) < max_papers:
        progressed = False
        for y in years:
            bucket = by_year[y]
            while idx_map[y] < len(bucket):
                cand = bucket[idx_map[y]]
                idx_map[y] += 1
                surnames = {a.split()[-1].lower() for a in cand.get("authors") or [] if a.split()}
                if surnames & seen_author_surnames and len(candidates) > max_papers * 2:
                    continue
                selected.append(cand)
                seen_author_surnames.update(surnames)
                progressed = True
                break
            if len(selected) >= max_papers:
                break
        if not progressed:
            break

    # Backfill if strict author dedup left slots open
    if len(selected) < max_papers:
        chosen_ids = {c["base_id"] for c in selected}
        for c in candidates:
            if c["base_id"] not in chosen_ids:
                selected.append(c)
                chosen_ids.add(c["base_id"])
            if len(selected) >= max_papers:
                break
    return selected


def safe_extract_tar(tar: tarfile.TarFile, dest: Path) -> int:
    dest_real = dest.resolve()
    count = 0
    for member in tar.getmembers():
        if not (member.isfile() or member.isdir()):
            continue
        target = (dest_real / member.name).resolve()
        if not (target == dest_real or str(target).startswith(str(dest_real) + os.sep)):
            continue
        if member.isdir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            src = tar.extractfile(member)
            if src is not None:
                with open(target, "wb") as out_f:
                    shutil.copyfileobj(src, out_f)
                count += 1
    return count


def fetch_version_source(version_id: str, v_dir: Path, force: bool = False) -> dict[str, Any]:
    """Download e-print TeX source (preferred) or PDF fallback for a specific arXiv version."""
    v_dir.mkdir(parents=True, exist_ok=True)
    tex_dir = v_dir / "tex_src"
    pdf_path = v_dir / "paper.pdf"
    txt_path = v_dir / "pdf_text.txt"
    status = {"version_id": version_id, "tex_ok": False, "pdf_ok": False, "note": ""}

    if tex_dir.exists() and any(tex_dir.rglob("*.tex")) and not force:
        status["tex_ok"] = True
        return status

    eprint_url = f"https://arxiv.org/e-print/{urllib.parse.quote(version_id)}"
    try:
        raw = http_get(eprint_url, timeout=45)
        if not raw.startswith(b"%PDF"):
            if tex_dir.exists():
                shutil.rmtree(tex_dir)
            tex_dir.mkdir(parents=True, exist_ok=True)
            extracted = False
            try:
                with tarfile.open(fileobj=io.BytesIO(raw), mode="r:*") as tf:
                    if safe_extract_tar(tf, tex_dir) > 0:
                        extracted = True
            except tarfile.TarError:
                pass
            if not extracted and raw[:2] == b"\x1f\x8b":
                try:
                    dec = gzip.decompress(raw)
                    if b"\\documentclass" in dec or b"\\begin{document}" in dec:
                        (tex_dir / "main.tex").write_bytes(dec)
                        extracted = True
                except Exception:
                    pass
            if not extracted and (b"\\documentclass" in raw or b"\\begin{document}" in raw):
                (tex_dir / "main.tex").write_bytes(raw)
                extracted = True
            if extracted and any(tex_dir.rglob("*.tex")):
                status["tex_ok"] = True
                time.sleep(0.5)
                return status
        else:
            pdf_path.write_bytes(raw)
            status["pdf_ok"] = True
    except Exception as exc:
        status["note"] = f"e-print error: {exc}"
    time.sleep(0.5)

    # PDF fallback if TeX was unavailable
    if not status["pdf_ok"] and not pdf_path.exists():
        try:
            pdf_raw = http_get(f"https://arxiv.org/pdf/{urllib.parse.quote(version_id)}.pdf", timeout=45)
            if pdf_raw.startswith(b"%PDF"):
                pdf_path.write_bytes(pdf_raw)
                status["pdf_ok"] = True
        except Exception as exc:
            status["note"] += f"; pdf error: {exc}"
        time.sleep(0.5)

    if status["pdf_ok"] and shutil.which("pdftotext"):
        subprocess.run(["pdftotext", str(pdf_path), str(txt_path)], capture_output=True, text=True)

    return status


def find_main_tex(tex_dir: Path) -> Path | None:
    tex_files = sorted(tex_dir.rglob("*.tex"))
    if not tex_files:
        return None
    scored: list[tuple[int, int, Path]] = []
    for tf in tex_files:
        try:
            c = strip_tex_comments(tf.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            continue
        sc = 0
        if "\\documentclass" in c:
            sc += 10
        if "\\begin{document}" in c:
            sc += 10
        if "\\section" in c:
            sc += 3
        # A short multi-file article can be bundled with longer standalone notes.
        if tf.stem.lower() in {"main", "paper", "manuscript"} and re.search(r"\\(?:input|include)\s*\{", c):
            sc += 4
        # Some JCP uploads include a standalone response with its own preamble.
        if re.fullmatch(r"(?:response|rebuttal|reply|cover[-_ ]?letter)(?:[-_ ].*)?", tf.stem, re.I):
            sc -= 5
        scored.append((sc, len(c), tf))
    scored.sort(key=lambda t: (t[0], t[1]), reverse=True)
    return scored[0][2] if scored else None


def expand_tex(main_tex: Path, base_dir: Path, visited: set[Path], depth: int = 0) -> str:
    if depth > 5 or main_tex.resolve() in visited:
        return ""
    visited.add(main_tex.resolve())
    try:
        raw = main_tex.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return ""
    clean = strip_tex_comments(raw)

    def repl(m: re.Match[str]) -> str:
        rel = m.group(1).strip()
        for root in (main_tex.parent, base_dir):
            cand = root / rel
            if cand.suffix == "":
                cand = cand.with_suffix(".tex")
            if cand.exists() and cand.is_file():
                return "\n" + expand_tex(cand, base_dir, visited, depth + 1) + "\n"
        return m.group(0)

    return re.sub(r"\\(?:input|include)\{([^}]+)\}", repl, clean)


def normalize_ws(s: str) -> str:
    return " ".join(s.split())


def extract_tex_structure(tex_dir: Path) -> dict[str, Any] | None:
    main_tex = find_main_tex(tex_dir)
    if main_tex is None:
        return None
    full = expand_tex(main_tex, tex_dir, set())
    doc_m = re.search(r"\\begin\{document\}(.*?)\\end\{document\}", full, re.S)
    body = doc_m.group(1) if doc_m else full

    # Abstract
    abs_m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", body, re.S)
    abstract = normalize_ws(abs_m.group(1)) if abs_m else ""
    if not abstract:
        am = re.search(r"\\abstract\{", full)
        if am:
            ab, _ = read_balanced(full, am.end() - 1, "{", "}")
            if ab:
                abstract = normalize_ws(ab)

    # Sections and section bodies
    sections: list[dict[str, Any]] = []
    sec_matches = list(re.finditer(r"\\(section|subsection)\*?(?:\[[^\]]*\])?\{", body))
    for i, sm in enumerate(sec_matches):
        title, end_pos = read_balanced(body, sm.end() - 1, "{", "}")
        if title is None:
            continue
        nxt = sec_matches[i + 1].start() if i + 1 < len(sec_matches) else len(body)
        sections.append(
            {
                "level": sm.group(1),
                "title": normalize_ws(title),
                "start": sm.start(),
                "body": body[end_pos:nxt],
            }
        )

    # Theorem-like environments (support common aliases like thm, lem, prop, cor, rem, assump, defn)
    alias_map = {
        "thm": "theorem",
        "theorem": "theorem",
        "lem": "lemma",
        "lemma": "lemma",
        "prop": "proposition",
        "proposition": "proposition",
        "cor": "corollary",
        "corol": "corollary",
        "corollary": "corollary",
        "rem": "remark",
        "rmk": "remark",
        "remark": "remark",
        "assump": "assumption",
        "assum": "assumption",
        "assumption": "assumption",
        "defn": "definition",
        "defi": "definition",
        "definition": "definition",
        "alg": "algorithm",
        "algorithm": "algorithm",
    }
    env_pat = re.compile(
        r"\\begin\{(" + "|".join(sorted(alias_map.keys(), key=len, reverse=True)) + r")\*?\}\s*(\[[^\]]*\])?(.*?)\\end\{\1\*?\}",
        re.S,
    )
    math_blocks: list[dict[str, Any]] = []
    counts = {k: 0 for k in THM_ENVS}
    for em in env_pat.finditer(body):
        kind = alias_map[em.group(1)]
        opt = normalize_ws(em.group(2) or "")
        inner = em.group(3)
        lbl_m = re.search(r"\\label\{([^}]+)\}", inner)
        label = lbl_m.group(1).strip() if lbl_m else ""
        text_clean = normalize_ws(re.sub(r"\\label\{[^}]+\}", "", inner))
        counts[kind] += 1
        math_blocks.append(
            {
                "kind": kind,
                "opt": opt,
                "label": label,
                "text": text_clean,
            }
        )

    # Captions
    captions: list[str] = []
    for cm in re.finditer(r"(?<!\\)(?:\\\\)*\\caption\*?(?=\s*[\[\{])", body):
        i = cm.end()
        while i < len(body) and body[i].isspace():
            i += 1
        if i < len(body) and body[i] == "[":
            _, i = read_balanced(body, i, "[", "]")
            while i < len(body) and body[i].isspace():
                i += 1
        if i < len(body) and body[i] == "{":
            cb, _ = read_balanced(body, i, "{", "}")
            if cb is not None:
                captions.append(normalize_ws(cb))

    # Figures & Tables counts
    fig_count = len(re.findall(r"\\begin\{figure\*?\}", body))
    tab_count = len(re.findall(r"\\begin\{table\*?\}", body))

    # Citations (\cite keys + resolved \bibitem entries if present in .tex or .bbl)
    cite_keys: set[str] = set()
    for cm in re.finditer(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", body):
        for k in cm.group(1).split(","):
            k = k.strip()
            if k:
                cite_keys.add(k)

    bib_entries: dict[str, str] = {}
    bib_sources = [full]
    for bbl in sorted(tex_dir.rglob("*.bbl")):
        try:
            bib_sources.append(bbl.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            pass
    for src in bib_sources:
        for bm in re.finditer(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\}|$)", src, re.S):
            k = bm.group(1).strip()
            v = normalize_ws(re.sub(r"\\(?:newblock|emph|textit|textbf|url)\b", "", bm.group(2)))[:220]
            if k:
                bib_entries[k] = v

    # Plain-ish word count of body
    plain_words = re.findall(r"[A-Za-z]{2,}", re.sub(r"\\[A-Za-z]+\*?", " ", body))

    return {
        "source_mode": "tex",
        "main_tex": str(main_tex.relative_to(tex_dir)),
        "word_count": len(plain_words),
        "abstract": abstract,
        "sections": sections,
        "math_blocks": math_blocks,
        "math_counts": counts,
        "fig_count": fig_count,
        "tab_count": tab_count,
        "captions": captions,
        "cite_keys": sorted(cite_keys),
        "bib_entries": bib_entries,
        "body": body,
    }


def extract_pdf_structure(txt_path: Path) -> dict[str, Any] | None:
    if not txt_path.exists():
        return None
    raw = txt_path.read_text(encoding="utf-8", errors="replace")
    abs_m = re.search(r"(?i)\bAbstract[.\s]+(.*?)(?=\n\s*(?:Key\s*words|1\.?\s+Introduction|AMS\s+subject))", raw, re.S)
    abstract = normalize_ws(abs_m.group(1))[:2000] if abs_m else ""
    sec_lines = re.findall(r"(?m)^(\d+(?:\.\d+)?)\.?\s+([A-Z][^\n]{3,90})$", raw)
    sections = [{"level": "subsection" if "." in num else "section", "title": normalize_ws(t), "body": ""} for num, t in sec_lines[:60]]
    counts = {k: len(re.findall(rf"(?m)^\s*{k}\s+\d", raw, re.I)) for k in THM_ENVS}
    captions = [
        normalize_ws(m.group(0))[:220]
        for m in re.finditer(r"(?m)^\s*(?:Figure|Fig\.|Table|TABLE)\s*[A-Z]?\d+(?:\.\d+)?[:.\s][^\n]{10,200}", raw)
    ]
    return {
        "source_mode": "pdf",
        "word_count": len(re.findall(r"[A-Za-z]{2,}", raw)),
        "abstract": abstract,
        "sections": sections,
        "math_blocks": [],
        "math_counts": counts,
        "fig_count": sum(1 for c in captions if re.match(r"^(?:Fig|Figure)", c, re.I)),
        "tab_count": sum(1 for c in captions if re.match(r"^Table", c, re.I)),
        "captions": captions,
        "cite_keys": [],
        "bib_entries": {},
        "body": raw,
    }


def sentence_lines(text: str) -> list[str]:
    clean = re.sub(r"\s+", " ", text).strip()
    if not clean:
        return []
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\\$0-9])", clean)
    return [p.strip() for p in parts if p.strip()]


def unified_sentence_diff(a: str, b: str, max_lines: int = 80) -> str:
    la = sentence_lines(a)
    lb = sentence_lines(b)
    diff = list(difflib.unified_diff(la, lb, fromfile="v1", tofile="vN", lineterm="", n=1))
    if not diff:
        return "(no substantive change)"
    if len(diff) > max_lines:
        diff = diff[:max_lines] + [f"... ({len(diff) - max_lines} more diff lines truncated)"]
    return "\n".join(diff)


def match_and_diff_math_blocks(
    b1: list[dict[str, Any]],
    b2: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Match theorem-like environments between v1 and vN by label then text similarity."""
    used1: set[int] = set()
    used2: set[int] = set()
    modified: list[dict[str, Any]] = []

    lbl_idx1 = {blk["label"]: i for i, blk in enumerate(b1) if blk["label"]}
    for j, blk2 in enumerate(b2):
        lbl = blk2["label"]
        if lbl and lbl in lbl_idx1 and lbl_idx1[lbl] not in used1:
            i = lbl_idx1[lbl]
            used1.add(i)
            used2.add(j)
            blk1 = b1[i]
            ratio = difflib.SequenceMatcher(None, blk1["text"], blk2["text"]).ratio()
            if ratio < 0.93 or blk1["opt"] != blk2["opt"] or blk1["kind"] != blk2["kind"]:
                modified.append({"v1": blk1, "vN": blk2, "similarity": round(ratio, 3)})

    # Second pass: match remaining by kind + similarity >= 0.55
    for j, blk2 in enumerate(b2):
        if j in used2:
            continue
        best_i = -1
        best_r = 0.0
        for i, blk1 in enumerate(b1):
            if i in used1 or blk1["kind"] != blk2["kind"]:
                continue
            r = difflib.SequenceMatcher(None, blk1["text"][:500], blk2["text"][:500]).ratio()
            if r > best_r:
                best_r = r
                best_i = i
        if best_i >= 0 and best_r >= 0.55:
            used1.add(best_i)
            used2.add(j)
            if best_r < 0.93:
                modified.append({"v1": b1[best_i], "vN": blk2, "similarity": round(best_r, 3)})

    added = [b2[j] for j in range(len(b2)) if j not in used2]
    removed = [b1[i] for i in range(len(b1)) if i not in used1]
    return added, removed, modified


def find_section_text(struct: dict[str, Any], pattern: str) -> str:
    chunks: list[str] = []
    for s in struct.get("sections") or []:
        if s["level"] == "section" and re.search(pattern, s["title"], re.I):
            chunks.append(f"## {s['title']}\n{s['body']}")
    return "\n\n".join(chunks)


def build_revision_diff(
    pid: str,
    meta: dict[str, Any],
    s1: dict[str, Any],
    sN: dict[str, Any],
    out_md: Path,
) -> dict[str, Any]:
    # Section outline diff
    sec1_titles = [f"{'  ' if s['level']=='subsection' else ''}{s['title']}" for s in s1["sections"]]
    secN_titles = [f"{'  ' if s['level']=='subsection' else ''}{s['title']}" for s in sN["sections"]]
    sec_diff_lines = [
        ln
        for ln in difflib.unified_diff(sec1_titles, secN_titles, fromfile="v1", tofile="vN", lineterm="", n=0)
        if not ln.startswith(("---", "+++", "@@"))
    ]

    # Math blocks diff
    added_m, removed_m, modified_m = match_and_diff_math_blocks(s1["math_blocks"], sN["math_blocks"])
    math_count_deltas = {
        k: sN["math_counts"].get(k, 0) - s1["math_counts"].get(k, 0)
        for k in THM_ENVS
        if sN["math_counts"].get(k, 0) != s1["math_counts"].get(k, 0)
    }

    # Captions diff
    cap1_set = set(s1["captions"])
    capN_set = set(sN["captions"])
    added_caps = [c for c in sN["captions"] if c not in cap1_set]
    removed_caps = [c for c in s1["captions"] if c not in capN_set]

    # Citations diff
    c1 = set(s1["cite_keys"])
    cN = set(sN["cite_keys"])
    added_cites = sorted(cN - c1)
    removed_cites = sorted(c1 - cN)

    # Abstract diff
    abs_ratio = difflib.SequenceMatcher(None, s1["abstract"], sN["abstract"]).ratio() if (s1["abstract"] or sN["abstract"]) else 1.0
    abs_changed = abs_ratio < 0.97

    # Key section diffs (Intro, Numerical Experiments, Conclusion)
    intro_diff = unified_sentence_diff(
        find_section_text(s1, r"intro"),
        find_section_text(sN, r"intro"),
        max_lines=75,
    )
    num_diff = unified_sentence_diff(
        find_section_text(s1, r"numerical|experiment|computational|example|simulation|test"),
        find_section_text(sN, r"numerical|experiment|computational|example|simulation|test"),
        max_lines=90,
    )
    conc_diff = unified_sentence_diff(
        find_section_text(s1, r"conclu|discussion|summary|outlook|final"),
        find_section_text(sN, r"conclu|discussion|summary|outlook|final"),
        max_lines=50,
    )

    word_delta = sN["word_count"] - s1["word_count"]
    word_rel = abs(word_delta) / max(s1["word_count"], 1)

    # Substantive change score
    signal_score = (
        len(added_m) * 4
        + len(removed_m) * 3
        + len(modified_m) * 3
        + len(sec_diff_lines) * 2
        + len(added_caps) * 3
        + min(len(added_cites), 15)
        + (5 if abs_changed else 0)
        + (6 if word_rel >= 0.08 else (2 if word_rel >= 0.03 else 0))
    )
    if signal_score >= 12:
        rev_class = "SUBSTANTIVE_REVISION"
    elif signal_score >= 4:
        rev_class = "MINOR_REVISION"
    else:
        rev_class = "COSMETIC_ONLY"

    # Build clean Markdown digest
    lines = [
        f"# Revision Forensics `{pid}`: {meta['title']}",
        "",
        f"- **arXiv versions**: `{meta['v1_id']}` ({meta['published']}) → `{meta['latest_id']}` ({meta['updated']}, **{meta['span_days']} days**)",
        f"- **Authors**: {', '.join(meta['authors'][:6])}{' et al.' if len(meta['authors']) > 6 else ''}",
        f"- **Journal ref**: {meta['journal_ref'] or '(via comment)'}",
        f"- **arXiv comment**: {meta['comment'] or '(none)'}",
        f"- **Source mode**: `v1={s1['source_mode']}`, `vN={sN['source_mode']}` | **Classification**: `{rev_class}` (signal={signal_score})",
        f"- **Body word delta**: {s1['word_count']} → {sN['word_count']} ({word_delta:+d}, {word_rel*100:.1f}%)",
        f"- **Figures / Tables**: figs {s1['fig_count']} → {sN['fig_count']}, tables {s1['tab_count']} → {sN['tab_count']}",
        f"- **Citations**: {len(c1)} → {len(cN)} (`+{len(added_cites)}` added, `-{len(removed_cites)}` removed)",
        f"- **Theorem-like count deltas**: "
        + (", ".join(f"{k}:{v:+d}" for k, v in math_count_deltas.items()) if math_count_deltas else "none"),
        f"- **Matched math statement edits**: `+{len(added_m)}` added, `-{len(removed_m)}` removed, `~{len(modified_m)}` modified",
        "",
        "## 1. Abstract Diff (`v1` → `vN`)",
        f"- Similarity: `{abs_ratio:.3f}`",
        "```diff",
        unified_sentence_diff(s1["abstract"], sN["abstract"], max_lines=45),
        "```",
        "",
        "## 2. Section & Subsection Outline Diff",
    ]
    if sec_diff_lines:
        lines += ["```diff"] + sec_diff_lines[:50] + ["```"]
    else:
        lines.append("(identical section outline)")

    lines += ["", "## 3. Mathematical Statements Diff (Assumptions, Lemmas, Theorems, Remarks)"]
    if added_m:
        lines.append(f"### Added in `vN` ({len(added_m)} total; showing up to 12)")
        for blk in added_m[:12]:
            hdr = f"`{blk['kind']}{blk['opt']}`" + (f" (`{blk['label']}`)" if blk["label"] else "")
            lines.append(f"- **ADDED {hdr}**: {blk['text'][:700]}{'...' if len(blk['text']) > 700 else ''}")
    if removed_m:
        lines.append(f"\n### Removed from `v1` ({len(removed_m)} total; showing up to 8)")
        for blk in removed_m[:8]:
            hdr = f"`{blk['kind']}{blk['opt']}`" + (f" (`{blk['label']}`)" if blk["label"] else "")
            lines.append(f"- **REMOVED {hdr}**: {blk['text'][:450]}{'...' if len(blk['text']) > 450 else ''}")
    if modified_m:
        lines.append(f"\n### Substantively Modified Statements ({len(modified_m)} total; showing up to 10)")
        modified_m.sort(key=lambda x: x["similarity"])
        for item in modified_m[:10]:
            b_old, b_new = item["v1"], item["vN"]
            hdr = f"`{b_new['kind']}{b_new['opt']}`" + (f" (`{b_new['label']}`)" if b_new["label"] else "")
            lines.append(f"\n#### Modified {hdr} (sim={item['similarity']})")
            lines.append("```diff")
            lines.append(unified_sentence_diff(b_old["text"][:1400], b_new["text"][:1400], max_lines=30))
            lines.append("```")
    if not (added_m or removed_m or modified_m):
        lines.append("(no matched TeX math-block differences; inspect text/section diffs below)")

    lines += ["", "## 4. Numerical Experiments, Figures & Tables Diff"]
    if added_caps or removed_caps:
        lines.append(f"- **Added/Changed Captions in `vN` ({len(added_caps)})**:")
        for c in added_caps[:12]:
            lines.append(f"  - `+` {c[:240]}")
        if removed_caps:
            lines.append(f"- **Removed/Replaced Captions from `v1` ({len(removed_caps)})**:")
            for c in removed_caps[:8]:
                lines.append(f"  - `-` {c[:200]}")
    lines += ["### Numerical Section Hunks", "```diff", num_diff, "```"]

    lines += ["", "## 5. Introduction & Conclusion Diff Hunks"]
    lines += ["### Introduction", "```diff", intro_diff, "```"]
    lines += ["### Conclusion / Discussion", "```diff", conc_diff, "```"]

    lines += ["", "## 6. Newly Added Citations in `vN`"]
    if added_cites:
        bibN = sN.get("bib_entries") or {}
        for ck in added_cites[:25]:
            desc = bibN.get(ck, "")
            lines.append(f"- `{ck}`" + (f": {desc}" if desc else ""))
        if len(added_cites) > 25:
            lines.append(f"- ... ({len(added_cites) - 25} more added citations)")
    else:
        lines.append("(no newly added \\cite keys detected)")

    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return {
        "id": pid,
        "base_id": meta["base_id"],
        "v1_id": meta["v1_id"],
        "latest_id": meta["latest_id"],
        "title": meta["title"],
        "authors": meta["authors"],
        "published": meta["published"],
        "updated": meta["updated"],
        "pub_year": meta.get("pub_year"),
        "span_days": meta.get("span_days", 0),
        "journal_ref": meta["journal_ref"],
        "comment": meta["comment"],
        "v1_mode": s1["source_mode"],
        "vN_mode": sN["source_mode"],
        "revision_class": rev_class,
        "signal_score": signal_score,
        "word_v1": s1["word_count"],
        "word_vN": sN["word_count"],
        "word_delta": word_delta,
        "abstract_changed": abs_changed,
        "section_diff_count": len(sec_diff_lines),
        "math_added": len(added_m),
        "math_removed": len(removed_m),
        "math_modified": len(modified_m),
        "math_count_deltas": math_count_deltas,
        "fig_delta": sN["fig_count"] - s1["fig_count"],
        "tab_delta": sN["tab_count"] - s1["tab_count"],
        "captions_added": len(added_caps),
        "cites_added": len(added_cites),
        "diff_file": str(out_md.relative_to(out_md.parent.parent.parent)),
    }


def write_cohort_index(out_dir: Path, journal_label: str, year_range: str, summaries: list[dict[str, Any]]) -> None:
    substantive = [s for s in summaries if s["revision_class"] == "SUBSTANTIVE_REVISION"]
    minor = [s for s in summaries if s["revision_class"] == "MINOR_REVISION"]
    cosmetic = [s for s in summaries if s["revision_class"] == "COSMETIC_ONLY"]

    lines = [
        f"# arXiv `v1 → vN` Revision Forensics Cohort: {journal_label} ({year_range})",
        "",
        f"- **Total analyzed pairs**: {len(summaries)} (`SUBSTANTIVE_REVISION`: {len(substantive)}, `MINOR_REVISION`: {len(minor)}, `COSMETIC_ONLY`: {len(cosmetic)})",
        f"- **Directory**: `{out_dir}`",
        "",
        "| ID | Versions (`v1 → vN`) | Span | Year | Class (Score) | Words Δ | Math (`+ / - / ~`) | Figs/Tabs Δ | Cites `+` | Diff File | Title |",
        "| :--- | :--- | ---: | ---: | :--- | ---: | :--- | :--- | ---: | :--- | :--- |",
    ]
    for s in sorted(summaries, key=lambda x: x["signal_score"], reverse=True):
        title = s["title"].replace("|", "/")
        if len(title) > 58:
            title = title[:55] + "..."
        lines.append(
            f"| `{s['id']}` | `{s['v1_id']} → v{s['latest_id'].split('v')[-1]}` | {s['span_days']}d | {s['pub_year'] or '-'} | "
            f"`{s['revision_class']}` ({s['signal_score']}) | {s['word_delta']:+d} | "
            f"`+{s['math_added']}/-{s['math_removed']}/~{s['math_modified']}` | "
            f"{s['fig_delta']:+d}/{s['tab_delta']:+d} | +{s['cites_added']} | `{s['diff_file']}` | {title} |"
        )

    lines += ["", "## Paper Metadata & Journal References"]
    for s in sorted(summaries, key=lambda x: x["signal_score"], reverse=True):
        lines.append(
            f"- **`{s['id']}`** ({s['latest_id']}, {s['published']} → {s['updated']}): *{s['title']}* — "
            f"{s['journal_ref'] or s['comment']}"
        )

    (out_dir / "COHORT_INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


LOCAL_JOURNALS = ("sinum", "siap", "mcomp", "jcp", "ip")


def journal_library(journal: str) -> Path:
    # Resolve the plugin symlink even when invoked from a manuscript workspace.
    override = os.environ.get(f"{journal.upper()}_LIBRARY")
    if override:
        return Path(override).expanduser().resolve()
    return (Path(__file__).resolve().parent / "../../../../../local-library" / journal).resolve()


def local_revision_pairs(cohort: Path) -> dict[str, dict[str, Any]]:
    manifest = cohort / "cohort_manifest.json"
    pairs = {}
    if manifest.is_file():
        for rec in json.loads(manifest.read_text(encoding="utf-8"))["papers"]:
            diff = (cohort / rec["diff_file"]).resolve()
            if cohort not in diff.parents or not diff.is_file():
                continue
            if all(any((diff.parent / v / "tex_src").rglob("*.tex"))
                   or (diff.parent / v / "pdf_text.txt").is_file() for v in ("v1", "vN")):
                pairs[rec["base_id"]] = rec
    return pairs


def main() -> int:
    ap = argparse.ArgumentParser(description="Mine multi-version arXiv papers from a target journal and extract semantic v1->vN diffs.")
    ap.add_argument("--journal", default="sinum", help="Journal preset (sinum, siap, sisc, siims, ip/inverse-problems, mcomp/math-comp, nm, jcp) or custom display name")
    ap.add_argument("--journal-query", action="append", default=[], help="Custom arXiv search query (repeatable; overrides preset queries if provided)")
    ap.add_argument("--match-regex", default="", help="Custom regex to verify journal_ref/comment acceptance")
    ap.add_argument("--years", default="2024-2026", help="Publication year range YYYY-YYYY (default: 2024-2026)")
    ap.add_argument("--min-span-days", type=int, help="Min days between v1 and vN (default: 30 for SIAP, 60 otherwise)")
    ap.add_argument("--max-papers", type=int, default=12, help="Target number of diverse multi-version papers to download & diff (default: 12)")
    ap.add_argument("--arxiv-ids", nargs="*", default=[], help="Explicit arXiv IDs to inspect instead of discovery search")
    ap.add_argument("--discover-only", action="store_true", help="Only list matching multi-version candidates without downloading")
    ap.add_argument("--out", help="Output cohort directory (required unless --discover-only)")
    ap.add_argument("--force", action="store_true", help="Re-download existing version sources")
    ap.add_argument("--offline", action="store_true", help="Only use the local Inverse Problems, JCP, SIAP, SINUM or Math. Comp. revision cohort")
    args = ap.parse_args()
    journal = args.journal.lower()
    if journal == "math-comp":
        journal = "mcomp"
    elif journal == "inverse-problems":
        journal = "ip"
    if args.min_span_days is None:
        args.min_span_days = 30 if journal == "siap" else 60
    use_library = journal in LOCAL_JOURNALS and not (args.force or args.journal_query or args.match_regex)
    if args.offline and not use_library:
        ap.error("--offline requires the Inverse Problems, JCP, SIAP, SINUM or Math. Comp. preset without custom queries, regex or --force")
    if args.max_papers < 1:
        ap.error("--max-papers must be positive")

    ym = re.match(r"^(\d{4})-(\d{4})$", args.years.strip())
    if not ym:
        ap.error("--years must be formatted as YYYY-YYYY (e.g. 2024-2026)")
    year_min, year_max = int(ym.group(1)), int(ym.group(2))

    preset = JOURNAL_PRESETS.get(journal)
    if preset:
        journal_label = preset["display"]
        queries = args.journal_query or preset["queries"]
        match_pat = args.match_regex or preset["match_regex"]
    else:
        journal_label = args.journal
        queries = args.journal_query or [f'jr:"{args.journal}"', f'co:"{args.journal}"']
        match_pat = args.match_regex or re.escape(args.journal)
    match_re = re.compile(match_pat, re.I)

    libraries = {name: journal_library(name) for name in LOCAL_JOURNALS}
    cached = {}
    if use_library:
        cohort = libraries[journal] / f"{journal}-2024-2026-cohort"
        cached = local_revision_pairs(cohort)
    candidates: list[dict[str, Any]] = []
    if args.arxiv_ids:
        bases = list(dict.fromkeys(normalize_base_id(x)[0] for x in args.arxiv_ids if x.strip()))
        candidates = [cached[b] for b in bases if b in cached]
        missing = [b for b in bases if b not in cached]
        if missing and args.offline:
            ap.error(f"No local {journal.upper()} revision pair for: {', '.join(missing)}")
        if missing:
            url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(','.join(missing))}&max_results={len(missing)}"
            for it in parse_feed(http_get(url)):
                it["pub_year"] = extract_pub_year(it)
                it["span_days"] = days_between(it["published"], it["updated"])
                if it["latest_version"] >= 2:
                    candidates.append(it)
        selected = candidates
    else:
        candidates = [
            p for p in cached.values() if year_min <= p["pub_year"] <= year_max
            and p["span_days"] >= args.min_span_days and is_confirmed_venue_paper(p, match_re)
        ]
        selected = select_diverse_cohort(candidates, args.max_papers)
        if len(selected) < args.max_papers and not args.offline:
            print(f"Discovering multi-version {journal_label} papers ({year_min}-{year_max})...", file=sys.stderr)
            remote = discover_candidates(queries, match_re, year_min, year_max, args.min_span_days)
            seen = {p["base_id"] for p in candidates}
            extra = [p for p in remote if p["base_id"] not in seen]
            candidates.extend(extra)
            selected.extend(select_diverse_cohort(extra, args.max_papers - len(selected)))

    if args.discover_only:
        print(f"# Candidate Multi-Version {journal_label} Papers ({len(candidates)} matched)\n")
        print("| Latest ID | v1 Date | vN Date | Span | Year | Journal Ref / Comment | Title |")
        print("| :--- | :--- | :--- | ---: | ---: | :--- | :--- |")
        for c in candidates[:50]:
            jinfo = (c["journal_ref"] or c["comment"]).replace("|", "/")
            if not c.get("doi") or c["doi"] not in jinfo:
                jinfo = jinfo[:48]
            print(
                f"| `{c['latest_id']}` | {c['published']} | {c['updated']} | {c['span_days']}d | "
                f"{c['pub_year'] or '-'} | {jinfo} | {c['title'].replace('|', '/')[:65]} |"
            )
        return 0

    if not args.out:
        ap.error("--out is required unless --discover-only is set")

    out_dir = Path(args.out).expanduser().resolve()
    if any(root == out_dir or root in out_dir.parents for root in libraries.values()):
        ap.error("Choose a working directory outside the read-only journal libraries")
    if not selected:
        ap.error("No matching revision pairs")
    papers_dir = out_dir / "papers"
    papers_dir.mkdir(parents=True, exist_ok=True)

    print(f"Selected {len(selected)} diverse papers from {len(candidates)} verified candidates.", file=sys.stderr)

    summaries: list[dict[str, Any]] = []
    # Preserve S identifiers referenced by the published referee skill.
    reserved = {p["id"] for p in cached.values()}
    idx = 0
    for meta in selected:
        if "diff_file" in meta:
            source = (cohort / meta["diff_file"]).parent
            print(f"[{meta['id']}] Reusing local revision pair {meta['base_id']}", file=sys.stderr)
            shutil.copytree(source, papers_dir / source.name, dirs_exist_ok=True)
            summaries.append(meta)
            continue
        idx += 1
        while f"S{idx}" in reserved:
            idx += 1
        pid = f"S{idx}"
        slug = re.sub(r"[^A-Za-z0-9._-]+", "_", meta["base_id"])
        pdir = papers_dir / f"{pid}_{slug}"
        pdir.mkdir(parents=True, exist_ok=True)
        print(f"[{pid}/{len(selected)}] Mining {meta['v1_id']} -> {meta['latest_id']} ({meta['span_days']}d)...", file=sys.stderr)

        st1 = fetch_version_source(meta["v1_id"], pdir / "v1", force=args.force)
        stN = fetch_version_source(meta["latest_id"], pdir / "vN", force=args.force)

        s1 = extract_tex_structure(pdir / "v1" / "tex_src") if st1["tex_ok"] else extract_pdf_structure(pdir / "v1" / "pdf_text.txt")
        sN = extract_tex_structure(pdir / "vN" / "tex_src") if stN["tex_ok"] else extract_pdf_structure(pdir / "vN" / "pdf_text.txt")

        if s1 is None or sN is None:
            print(f"  [skip] Could not extract comparable sources for {meta['base_id']} (v1={st1}, vN={stN})", file=sys.stderr)
            continue

        diff_md = pdir / "revision_diff.md"
        summary = build_revision_diff(pid, meta, s1, sN, diff_md)
        summaries.append(summary)
        print(
            f"  -> {summary['revision_class']} (score={summary['signal_score']}, "
            f"words {summary['word_delta']:+d}, math +{summary['math_added']}/-{summary['math_removed']}/~{summary['math_modified']}, "
            f"cites +{summary['cites_added']})",
            file=sys.stderr,
        )

    manifest = {
        "schema_version": 1,
        "journal": journal_label,
        "years": args.years,
        "min_span_days": args.min_span_days,
        "candidate_count": len(candidates),
        "analyzed_count": len(summaries),
        "papers": summaries,
    }
    (out_dir / "cohort_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    write_cohort_index(out_dir, journal_label, args.years, summaries)

    print(f"Mined {len(summaries)} revision pairs at {out_dir}")
    print(f"Index: {out_dir / 'COHORT_INDEX.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
