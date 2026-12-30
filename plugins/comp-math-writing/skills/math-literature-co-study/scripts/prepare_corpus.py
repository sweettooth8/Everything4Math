#!/usr/bin/env python3
"""Prepare an evidence-rich authoritative literature corpus for joint AGY + Codex co-study.

Supports:
  1. Searching arXiv metadata (--search) to discover candidate reference papers.
  2. Fetching arXiv .tex sources (e-print) + PDFs (--arxiv ID ...).
  3. Ingesting local PDFs, .tex files, or source directories (--local PATH ...).
  4. Extracting clean text, LaTeX structural digests (class, sections, theorem cadence,
     captions, table/figure macros, numerical experiments excerpt), and rendering top
     figure/table PDF pages to PNGs via pdftoppm for joint visual inspection.
"""

from __future__ import annotations

import argparse
import gzip
import io
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import tarfile
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

USER_AGENT = "comp-math-writing-co-study/1.2 (mailto:research@local)"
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

REJECT_STATUS_RE = re.compile(
    r"\b(submitted\s+to|under\s+review|in\s+review|under\s+revision|in\s+revision|preprint\s+submitted|manuscript\s+submitted)\b",
    re.I,
)
ACCEPT_STATUS_RE = re.compile(
    r"\b(accepted|to\s+appear|published|forthcoming|in\s+press|appeared\s+in|final\s+version|author'?s\s+accepted)\b",
    re.I,
)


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


def normalize_arxiv_id(raw: str) -> str:
    s = raw.strip()
    s = re.sub(r"^https?://(?:export\.)?arxiv\.org/(?:abs|pdf|e-print)/", "", s, flags=re.I)
    s = re.sub(r"^arXiv:", "", s, flags=re.I)
    s = re.sub(r"\.pdf$", "", s, flags=re.I)
    return s.strip("/")


def http_get(url: str, timeout: int = 30) -> tuple[bytes, dict[str, str]]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        headers = {k.lower(): v for k, v in resp.headers.items()}
        return resp.read(), headers


def parse_arxiv_feed(xml_bytes: bytes) -> list[dict[str, Any]]:
    root = ET.fromstring(xml_bytes)
    entries: list[dict[str, Any]] = []
    for entry in root.findall("atom:entry", ATOM_NS):
        id_url = (entry.findtext("atom:id", "", ATOM_NS) or "").strip()
        arxiv_id = normalize_arxiv_id(id_url)
        title = " ".join((entry.findtext("atom:title", "", ATOM_NS) or "").split())
        summary = " ".join((entry.findtext("atom:summary", "", ATOM_NS) or "").split())
        published = (entry.findtext("atom:published", "", ATOM_NS) or "").strip()
        updated = (entry.findtext("atom:updated", "", ATOM_NS) or "").strip()
        journal_ref = " ".join((entry.findtext("arxiv:journal_ref", "", ATOM_NS) or "").split())
        comment = " ".join((entry.findtext("arxiv:comment", "", ATOM_NS) or "").split())
        doi = (entry.findtext("arxiv:doi", "", ATOM_NS) or "").strip()
        authors = [
            " ".join((a.findtext("atom:name", "", ATOM_NS) or "").split())
            for a in entry.findall("atom:author", ATOM_NS)
        ]
        prim = entry.find("arxiv:primary_category", ATOM_NS)
        primary_cat = prim.attrib.get("term", "") if prim is not None else ""
        cats = [c.attrib.get("term", "") for c in entry.findall("atom:category", ATOM_NS)]
        if arxiv_id:
            entries.append(
                {
                    "arxiv_id": arxiv_id,
                    "title": title,
                    "authors": authors,
                    "published": published[:10],
                    "updated": updated[:10],
                    "journal_ref": journal_ref,
                    "comment": comment,
                    "doi": doi,
                    "primary_category": primary_cat,
                    "categories": cats,
                    "summary": summary,
                }
            )
    return entries


def search_arxiv(query: str, max_results: int, sort_by: str = "relevance") -> list[dict[str, Any]]:
    params = urllib.parse.urlencode(
        {
            "search_query": query,
            "start": 0,
            "max_results": max_results,
            "sortBy": sort_by,
            "sortOrder": "descending",
        }
    )
    url = f"https://export.arxiv.org/api/query?{params}"
    xml_bytes, _ = http_get(url, timeout=35)
    return parse_arxiv_feed(xml_bytes)


def parse_year_window(spec: str) -> tuple[int, int]:
    m = re.match(r"^\s*(\d{4})\s*[-–:]\s*(\d{4})\s*$", spec)
    if m:
        return int(m.group(1)), int(m.group(2))
    y = int(spec.strip())
    return y, y


def infer_pub_year(entry: dict[str, Any]) -> int | None:
    for field in (entry.get("journal_ref", ""), entry.get("comment", "")):
        if not field:
            continue
        # 1. Prefer explicit parenthesized publication years like "(2025)" or "(2017)"
        paren_years = [int(y) for y in re.findall(r"\(\s*(20[1-3]\d)\s*\)", field)]
        if paren_years:
            return max(paren_years)
        # 2. Otherwise strip page ranges like "2025-2049" or "pp. 2024--2050" or ":2025-2049"
        cleaned = re.sub(r"(?:pp?\.?\s*|:\s*)?\b\d{3,4}\s*[-–—]{1,2}\s*\d{3,4}\b", " ", field)
        years = [int(y) for y in re.findall(r"\b(20[1-3]\d)\b", cleaned)]
        if years:
            return max(years)
    for field in (entry.get("updated", ""), entry.get("published", "")):
        if len(field) >= 4 and field[:4].isdigit():
            return int(field[:4])
    return None


def is_confirmed_journal_paper(entry: dict[str, Any], match_re: re.Pattern[str]) -> bool:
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
    jr = entry.get("journal_ref", "")
    co = entry.get("comment", "")
    if jr and match_re.search(jr) and not REJECT_STATUS_RE.search(jr):
        return True
    if co and match_re.search(co) and ACCEPT_STATUS_RE.search(co) and not REJECT_STATUS_RE.search(co):
        return True
    return False


LOCAL_JOURNALS = ("sinum", "siap", "mcomp", "jcp", "ip")


def journal_library(journal: str) -> Path:
    # Resolve the plugin symlink even when invoked from a manuscript workspace.
    override = os.environ.get(f"{journal.upper()}_LIBRARY")
    if override:
        return Path(override).expanduser().resolve()
    return (Path(__file__).resolve().parent / "../../../../../local-library" / journal).resolve()


def local_journal_papers(library: Path, journal: str) -> dict[str, tuple[dict[str, Any], Path]]:
    """Index the prepared corpus by exact arXiv version, without contacting arXiv."""
    # Historical papers are indexed for reuse but profiled separately.
    papers = {}
    for collection in (f"{journal}-baseline-2024-2026", f"{journal}-classics"):
        corpus = library / collection / "corpus"
        manifest = corpus / "manifest.json"
        if not manifest.is_file():
            continue
        for rec in json.loads(manifest.read_text(encoding="utf-8"))["papers"]:
            folder = (corpus / rec["dir"]).resolve()
            if corpus not in folder.parents or not (folder / "paper.pdf").is_file():
                continue
            meta = dict(rec["meta"], pub_year=rec["pub_year"])
            papers.setdefault(rec["arxiv_id"], (meta, folder))
    return papers


def revision_sources(library: Path, journal: str, requested: list[str]) -> dict[str, tuple[dict[str, Any], Path]]:
    """Serve explicit IDs from the TeX pairs without adding drafts to journal searches."""
    cohort = library / f"{journal}-2024-2026-cohort"
    manifest = cohort / "cohort_manifest.json"
    sources = {}
    if requested and manifest.is_file():
        for pair in json.loads(manifest.read_text(encoding="utf-8"))["papers"]:
            for version, aid in (("v1", pair["v1_id"]), ("vN", pair["latest_id"])):
                if aid not in requested and not (version == "vN" and pair["base_id"] in requested):
                    continue
                folder = (cohort / pair["diff_file"]).resolve().parent / version
                if cohort not in folder.parents or not any((folder / "tex_src").rglob("*.tex")):
                    continue
                meta = {k: pair[k] for k in ("title", "authors", "published")}
                meta["arxiv_id"] = aid
                if version == "vN":
                    meta.update(pub_year=pair["pub_year"], journal_ref=pair["journal_ref"])
                else:
                    meta["comment"] = "Initial arXiv draft. Bibliographic title from the revision pair."
                sources[aid] = (meta, folder)
    return sources


def local_journal_hits(papers, journal: str, years: str, topic: str) -> list[dict[str, Any]]:
    start, end = parse_year_window(years)
    terms = [t.strip().casefold() for t in re.split(r"\s+OR\s+|[,;]+", topic, flags=re.I) if t.strip()]
    venue = re.compile(JOURNAL_PRESETS[journal]["match_regex"], re.I)
    hits = []
    for meta, _ in papers.values():
        if not start <= meta["pub_year"] <= end or not is_confirmed_journal_paper(meta, venue):
            continue
        text = " ".join([meta["title"], meta.get("arxiv_title", ""),
                         meta.get("summary", ""), *meta["authors"]]).casefold()
        if not terms or any(term in text for term in terms):
            hits.append(meta)
    return hits


def select_papers(candidates, max_results: int, stratify_years: bool) -> list[dict[str, Any]]:
    if not stratify_years or len(candidates) <= max_results:
        return candidates[:max_results]
    by_year: dict[int, list[dict[str, Any]]] = {}
    for c in candidates:
        by_year.setdefault(int(c["pub_year"]), []).append(c)
    selected = []
    for i in range(max(map(len, by_year.values()))):
        for year in sorted(by_year, reverse=True):
            if i < len(by_year[year]):
                selected.append(by_year[year][i])
                if len(selected) == max_results:
                    return selected
    return selected


def discover_verified_journal_papers(
    journal_key: str,
    years_spec: str,
    topic: str,
    max_results: int,
    stratify_years: bool = True,
) -> list[dict[str, Any]]:
    preset = JOURNAL_PRESETS[journal_key]
    match_re = re.compile(preset["match_regex"], re.I)
    y_min, y_max = parse_year_window(years_spec)

    # Build topic clause if user provided subfield keywords
    topic_clause = ""
    topic_terms: list[str] = []
    if topic.strip():
        raw_parts = [t.strip() for t in re.split(r"\s+OR\s+|[,;]+", topic.strip()) if t.strip()]
        topic_terms = raw_parts
        quoted = [f'all:"{t}"' if " " in t else f"all:{t}" for t in raw_parts[:5]]
        topic_clause = "(" + " OR ".join(quoted) + ")"

    seen: dict[str, dict[str, Any]] = {}
    per_query = max(40, min(150, max_results * 4))
    for q_base in preset["queries"]:
        q = f"({q_base}) AND {topic_clause}" if topic_clause else q_base
        try:
            hits = search_arxiv(q, max_results=per_query, sort_by="lastUpdatedDate")
        except Exception as exc:
            print(f"[warn] arXiv query failed ({q}): {exc}", file=sys.stderr)
            continue
        for h in hits:
            base = re.sub(r"v\d+$", "", h["arxiv_id"])
            if base in seen:
                continue
            if not is_confirmed_journal_paper(h, match_re):
                continue
            py = infer_pub_year(h)
            if py is None or not (y_min <= py <= y_max):
                continue
            h["pub_year"] = py
            seen[base] = h
        time.sleep(0.6)

    candidates = sorted(
        seen.values(),
        key=lambda x: (x.get("pub_year", 0), x.get("updated", ""), x["arxiv_id"]),
        reverse=True,
    )
    return select_papers(candidates, max_results, stratify_years)


def fetch_arxiv_metadata(arxiv_id: str) -> dict[str, Any]:
    url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(arxiv_id)}"
    try:
        xml_bytes, _ = http_get(url, timeout=25)
        items = parse_arxiv_feed(xml_bytes)
        if items:
            return items[0]
    except Exception as exc:
        print(f"[warn] metadata fetch failed for {arxiv_id}: {exc}", file=sys.stderr)
    return {"arxiv_id": arxiv_id, "title": arxiv_id, "authors": [], "published": "", "journal_ref": ""}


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


def download_arxiv_artifacts(
    arxiv_id: str,
    paper_dir: Path,
    force: bool = False,
    skip_pdf: bool = False,
    pre_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    meta = pre_meta if pre_meta is not None else fetch_arxiv_metadata(arxiv_id)
    pdf_path = paper_dir / "paper.pdf"
    tex_dir = paper_dir / "tex_src"
    info: dict[str, Any] = {
        "source_type": "arxiv",
        "arxiv_id": arxiv_id,
        "meta": meta,
        "pdf_downloaded": False,
        "tex_downloaded": False,
        "notes": [],
    }

    # 1. PDF download
    if skip_pdf:
        info["pdf_downloaded"] = pdf_path.exists()
    elif pdf_path.exists() and not force:
        info["pdf_downloaded"] = True
    else:
        pdf_url = f"https://arxiv.org/pdf/{urllib.parse.quote(arxiv_id)}.pdf"
        try:
            data, _ = http_get(pdf_url, timeout=45)
            if data.startswith(b"%PDF"):
                pdf_path.write_bytes(data)
                info["pdf_downloaded"] = True
            else:
                info["notes"].append(f"PDF response from {pdf_url} did not start with %PDF")
        except Exception as exc:
            info["notes"].append(f"PDF download failed: {exc}")
        time.sleep(0.5)

    # 2. TeX e-print download
    if tex_dir.exists() and any(tex_dir.rglob("*.tex")) and not force:
        info["tex_downloaded"] = True
    else:
        eprint_url = f"https://arxiv.org/e-print/{urllib.parse.quote(arxiv_id)}"
        try:
            raw, _ = http_get(eprint_url, timeout=45)
            if raw.startswith(b"%PDF"):
                info["notes"].append("arXiv e-print is PDF-only (no TeX source available)")
            else:
                if tex_dir.exists():
                    shutil.rmtree(tex_dir)
                tex_dir.mkdir(parents=True, exist_ok=True)
                extracted = False
                # Attempt tar (gzip/bz2/xz/plain)
                try:
                    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:*") as tf:
                        n_files = safe_extract_tar(tf, tex_dir)
                        if n_files > 0:
                            extracted = True
                except tarfile.TarError:
                    pass
                # Attempt single gzipped .tex file
                if not extracted and raw[:2] == b"\x1f\x8b":
                    try:
                        decompressed = gzip.decompress(raw)
                        if b"\\documentclass" in decompressed or b"\\begin{document}" in decompressed:
                            (tex_dir / "main.tex").write_bytes(decompressed)
                            extracted = True
                    except Exception:
                        pass
                # Attempt plain .tex file
                if not extracted and (b"\\documentclass" in raw or b"\\begin{document}" in raw):
                    (tex_dir / "main.tex").write_bytes(raw)
                    extracted = True

                if extracted and any(tex_dir.rglob("*.tex")):
                    info["tex_downloaded"] = True
                else:
                    info["notes"].append("e-print downloaded but no .tex files found")
        except Exception as exc:
            info["notes"].append(f"e-print download failed: {exc}")
        time.sleep(0.5)

    return info


def reuse_local_paper(meta: dict[str, Any], source: Path, dest: Path, skip_pdf: bool) -> dict[str, Any]:
    # Keep generated digests, rendering options and all writes in the working corpus.
    has_tex = any((source / "tex_src").rglob("*.tex"))
    if has_tex:
        shutil.copytree(source / "tex_src", dest / "tex_src", dirs_exist_ok=True)
    has_pdf = not skip_pdf and (source / "paper.pdf").is_file()
    if has_pdf:
        shutil.copy2(source / "paper.pdf", dest / "paper.pdf")
    if (source / "text.txt").is_file():
        shutil.copy2(source / "text.txt", dest / "text.txt")
    label = f"{source.parent.name}/{source.name}" if source.name in ("v1", "vN") else source.name
    notes = [f"Reused local journal library: {label}"]
    if source.name == "v1":
        notes.append(meta["comment"])
    return {
        "source_type": "arxiv", "arxiv_id": meta["arxiv_id"], "meta": meta,
        "pdf_downloaded": has_pdf, "tex_downloaded": has_tex,
        "notes": notes,
    }


def ingest_local_source(src_path: Path, paper_dir: Path) -> dict[str, Any]:
    src = src_path.expanduser().resolve()
    pdf_path = paper_dir / "paper.pdf"
    tex_dir = paper_dir / "tex_src"
    info: dict[str, Any] = {
        "source_type": "local",
        "local_path": str(src),
        "meta": {"title": src.stem, "authors": [], "published": "", "journal_ref": "local"},
        "pdf_downloaded": False,
        "tex_downloaded": False,
        "notes": [],
    }
    if not src.exists():
        info["notes"].append(f"Local path not found: {src}")
        return info

    if src.is_file():
        if src.suffix.lower() == ".pdf":
            shutil.copy2(src, pdf_path)
            info["pdf_downloaded"] = True
        elif src.suffix.lower() == ".tex":
            tex_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, tex_dir / src.name)
            info["tex_downloaded"] = True
        else:
            info["notes"].append(f"Unsupported local file extension: {src.suffix}")
    elif src.is_dir():
        pdfs = sorted(src.glob("*.pdf"))
        if pdfs:
            shutil.copy2(pdfs[0], pdf_path)
            info["pdf_downloaded"] = True
        tex_files = list(src.rglob("*.tex"))
        if tex_files:
            tex_dir.mkdir(parents=True, exist_ok=True)
            for tf in tex_files:
                rel = tf.relative_to(src)
                dst = tex_dir / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(tf, dst)
            info["tex_downloaded"] = True
    return info


def expand_tex_inputs(main_tex: Path, base_dir: Path, visited: set[Path], depth: int = 0) -> str:
    if depth > 5 or main_tex.resolve() in visited:
        return ""
    visited.add(main_tex.resolve())
    try:
        raw = main_tex.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return ""
    clean = strip_tex_comments(raw)

    def repl(match: re.Match[str]) -> str:
        rel = match.group(1).strip()
        cand = (main_tex.parent / rel)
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


def find_main_tex(tex_dir: Path) -> Path | None:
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


def extract_captions(tex_clean: str) -> list[dict[str, Any]]:
    captions: list[dict[str, Any]] = []
    for m in re.finditer(r"(?<!\\)(?:\\\\)*\\caption\*?(?=\s*[\[\{])", tex_clean):
        i = m.end()
        while i < len(tex_clean) and tex_clean[i].isspace():
            i += 1
        if i < len(tex_clean) and tex_clean[i] == "[":
            _, i = read_balanced(tex_clean, i, "[", "]")
            while i < len(tex_clean) and tex_clean[i].isspace():
                i += 1
        if i < len(tex_clean) and tex_clean[i] == "{":
            body, _ = read_balanced(tex_clean, i, "{", "}")
            if body is not None:
                compact = " ".join(body.split())
                captions.append({"text": compact, "length": len(compact)})
    return captions


def analyze_tex(tex_dir: Path, out_md: Path) -> dict[str, Any]:
    main_tex = find_main_tex(tex_dir)
    if main_tex is None:
        return {}
    full_tex = expand_tex_inputs(main_tex, tex_dir, set())

    docclass_m = re.search(r"\\documentclass(?:\[[^\]]*\])?\{[^}]+\}", full_tex)
    docclass = docclass_m.group(0) if docclass_m else "(unknown)"

    packages: list[str] = []
    for pm in re.finditer(r"\\usepackage(?:\[[^\]]*\])?\{([^}]+)\}", full_tex):
        for pkg in pm.group(1).split(","):
            pkg = pkg.strip()
            if pkg and pkg not in packages:
                packages.append(pkg)

    # Abstract (standard \begin{abstract} or class-specific \RRabstract{...} / \abstract{...})
    abs_m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", full_tex, re.S)
    abstract = " ".join(abs_m.group(1).split()) if abs_m else ""
    if not abstract:
        alt_abs = re.search(r"\\(?:RRabstract|abstract)\{", full_tex)
        if alt_abs:
            body, _ = read_balanced(full_tex, alt_abs.end() - 1, "{", "}")
            if body:
                abstract = " ".join(body.split())

    # Section hierarchy
    sections: list[tuple[str, str]] = []
    for sm in re.finditer(r"\\(section|subsection|subsubsection)\*?(?:\[[^\]]*\])?\{", full_tex):
        brace_idx = sm.end() - 1
        title, _ = read_balanced(full_tex, brace_idx, "{", "}")
        if title is not None:
            sections.append((sm.group(1), " ".join(title.split())))

    # Theorem-like environments
    thm_envs = ("assumption", "definition", "lemma", "proposition", "theorem", "corollary", "remark")
    thm_counts: dict[str, int] = {k: 0 for k in thm_envs}
    thm_with_opt_title = 0
    thm_samples: list[str] = []
    env_pat = re.compile(r"\\begin\{(" + "|".join(thm_envs) + r")\}\s*(\[[^\]]*\])?")
    # Count the underlying theorem in thm-restate declarations, once per definition.
    statement_tex = re.sub(
        r"\\begin\{restatable\*?\}\s*(\[[^\]]*\])?\s*\{([\w*]+)\}\s*\{[^}]+\}",
        r"\\begin{\2}\1", full_tex,
    )
    for tm in env_pat.finditer(statement_tex):
        kind = tm.group(1)
        opt = (tm.group(2) or "").strip()
        thm_counts[kind] += 1
        if opt:
            thm_with_opt_title += 1
        if len(thm_samples) < 25:
            snippet = " ".join(statement_tex[tm.end() : tm.end() + 180].split())
            thm_samples.append(f"- `{kind}{opt}`: {snippet[:140]}...")

    # Captions
    captions = extract_captions(full_tex)
    cap_lens = [c["length"] for c in captions]
    cap_median = round(statistics.median(cap_lens), 1) if cap_lens else 0
    cap_max = max(cap_lens) if cap_lens else 0

    # Plotting & table markup signals
    inc_graphics = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{[^}]+\}", full_tex)
    has_pgfplots = "\\begin{axis}" in full_tex or "pgfplots" in packages
    has_tikz = "\\begin{tikzpicture}" in full_tex or "tikz" in packages
    has_booktabs = "\\toprule" in full_tex or "booktabs" in packages
    table_count = len(re.findall(r"\\begin\{table\*?\}", full_tex))
    figure_count = len(re.findall(r"\\begin\{figure\*?\}", full_tex))

    # Extract numerical experiments section(s)
    num_excerpt = ""
    sec_matches = list(re.finditer(r"\\section\*?(?:\[[^\]]*\])?\{", full_tex))
    for idx_s, sm in enumerate(sec_matches):
        title, _ = read_balanced(full_tex, sm.end() - 1, "{", "}")
        if title and re.search(r"numerical|experiment|computational|example|simulation|benchmark|test", title, re.I):
            start = sm.start()
            end = sec_matches[idx_s + 1].start() if idx_s + 1 < len(sec_matches) else len(full_tex)
            num_excerpt = full_tex[start:end][:12000]
            break

    # Extract introduction excerpt
    intro_excerpt = ""
    for idx_s, sm in enumerate(sec_matches[:2]):
        title, _ = read_balanced(full_tex, sm.end() - 1, "{", "}")
        if title and re.search(r"intro", title, re.I):
            start = sm.start()
            end = sec_matches[idx_s + 1].start() if idx_s + 1 < len(sec_matches) else len(full_tex)
            intro_excerpt = full_tex[start:end][:10000]
            break

    # Macro declarations sample
    macros = re.findall(r"\\(?:newcommand|renewcommand|DeclareMathOperator|newtheorem)\*?(?:\{[^}]+\}|\\[A-Za-z]+)[^\n]{0,120}", full_tex)

    md_parts = [
        f"# LaTeX Structural Digest (`{main_tex.relative_to(tex_dir)}`)",
        "",
        f"- **Document class**: `{docclass}`",
        f"- **Packages ({len(packages)})**: `{', '.join(packages[:35])}`",
        f"- **Sections**: {sum(1 for lvl, _ in sections if lvl == 'section')} top-level ({len(sections)} total)",
        f"- **Theorem-like counts**: " + ", ".join(f"{k}={v}" for k, v in thm_counts.items() if v > 0),
        f"- **Optional `[...]` theorem titles**: {thm_with_opt_title} / {sum(thm_counts.values())}",
        f"- **Figures / Tables**: {figure_count} figures, {table_count} tables (pgfplots={has_pgfplots}, tikz={has_tikz}, booktabs={has_booktabs})",
        f"- **Captions ({len(captions)})**: median={cap_median} chars, max={cap_max} chars",
        "",
        "## Abstract",
        abstract or "(not found in \\begin{abstract})",
        "",
        "## Section Outline",
    ]
    for lvl, title in sections[:80]:
        indent = "  " * (0 if lvl == "section" else (1 if lvl == "subsection" else 2))
        md_parts.append(f"{indent}- {title}")

    md_parts += ["", "## Theorem-like Environment Samples"] + (thm_samples or ["(none found)"])
    md_parts += ["", "## Figure & Table Captions"]
    for idx_c, c in enumerate(captions[:30], 1):
        md_parts.append(f"{idx_c}. ({c['length']} chars) {c['text']}")
    if not captions:
        md_parts.append("(none found)")

    md_parts += ["", "## Figure Inclusion & Macro Samples"]
    for ig in inc_graphics[:20]:
        md_parts.append(f"- `{ig}`")
    for mc in macros[:25]:
        md_parts.append(f"- `{mc.strip()}`")

    if intro_excerpt:
        md_parts += ["", "## Introduction Excerpt (LaTeX)", "```latex", intro_excerpt, "```"]
    if num_excerpt:
        md_parts += ["", "## Numerical Experiments Excerpt (LaTeX)", "```latex", num_excerpt, "```"]

    out_md.write_text("\n".join(md_parts) + "\n", encoding="utf-8")

    return {
        "main_tex": str(main_tex.relative_to(tex_dir)),
        "documentclass": docclass,
        "top_sections": sum(1 for lvl, _ in sections if lvl == "section"),
        "theorem_counts": thm_counts,
        "theorem_total": sum(thm_counts.values()),
        "theorem_opt_titles": thm_with_opt_title,
        "figure_count": figure_count,
        "table_count": table_count,
        "caption_count": len(captions),
        "caption_median_chars": cap_median,
        "caption_max_chars": cap_max,
        "has_pgfplots": has_pgfplots,
        "has_tikz": has_tikz,
        "has_booktabs": has_booktabs,
    }


def analyze_pdf(
    pdf_path: Path,
    paper_dir: Path,
    max_fig_pages: int = 4,
    dpi: int = 150,
) -> dict[str, Any]:
    stats: dict[str, Any] = {
        "pages": 0,
        "pdf_title": "",
        "text_extracted": False,
        "figure_pages": [],
        "rendered_images": [],
        "pdf_caption_samples": [],
    }
    if not pdf_path.exists():
        return stats

    if shutil.which("pdfinfo"):
        res = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True)
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if line.startswith("Pages:"):
                    try:
                        stats["pages"] = int(line.split(":", 1)[1].strip())
                    except ValueError:
                        pass
                elif line.startswith("Title:"):
                    stats["pdf_title"] = line.split(":", 1)[1].strip()

    text_path = paper_dir / "text.txt"
    pages_text: list[str] = []
    if shutil.which("pdftotext"):
        res = subprocess.run(["pdftotext", str(pdf_path), str(text_path)], capture_output=True, text=True)
        if res.returncode == 0 and text_path.exists():
            stats["text_extracted"] = True
            full_text = text_path.read_text(encoding="utf-8", errors="replace")
            pages_text = full_text.split("\f")
            if pages_text and not pages_text[-1].strip():
                pages_text = pages_text[:-1]
            if stats["pages"] == 0:
                stats["pages"] = len(pages_text)

    # Score pages for actual figure/table captions (line-start captions first, fallback to mentions)
    fig_cap_pat = re.compile(
        r"(?m)^\s*(?:Figure|Fig\.|FIG\.)\s*[A-Z]?\d+(?:\.\d+)?(?:\s*[:.\-\u2014]|\s*$)"
    )
    tab_cap_pat = re.compile(
        r"(?m)^\s*(?:Table|TABLE)\s*[A-Z]?\d+(?:\.\d+)?(?:\s*[:.\-\u2014]|\s*$)"
    )
    scored_pages: list[tuple[float, int, bool, bool]] = []
    fallback_pages: list[tuple[float, int, bool, bool]] = []

    for p_idx, ptxt in enumerate(pages_text, 1):
        fig_caps = fig_cap_pat.findall(ptxt)
        tab_caps = tab_cap_pat.findall(ptxt)
        if fig_caps or tab_caps:
            for cm in re.finditer(
                r"(?m)^\s*(?:Figure|Fig\.|FIG\.|Table|TABLE)\s*[A-Z]?\d+(?:\.\d+)?[^\n]{0,220}",
                ptxt,
            ):
                if len(stats["pdf_caption_samples"]) < 15:
                    stats["pdf_caption_samples"].append(f"p.{p_idx}: {' '.join(cm.group(0).split())}")
            score = 5.0 * len(fig_caps) + 4.0 * len(tab_caps)
            # Prefer data/result figure pages over pure domain-setup diagrams or title pages
            if re.search(
                r"\b(convergence|error|rate|order|curve|noise|residual|iteration|comparison|spectrum|singular|surface)\b",
                ptxt,
                re.I,
            ):
                score += 2.0
            if p_idx == 1:
                score -= 2.0
            scored_pages.append((score, p_idx, bool(fig_caps), bool(tab_caps)))
            continue

        # Fallback if a PDF has non-standard caption formatting
        fig_hits = set(re.findall(r"\b(?:Figure|Fig\.|FIG\.)\s*(\d+)", ptxt))
        tab_hits = set(re.findall(r"\b(?:Table|TABLE)\s*(\d+)", ptxt))
        if fig_hits or tab_hits:
            score = 2.0 * len(fig_hits) + 1.5 * len(tab_hits)
            if p_idx == 1:
                score -= 2.0
            if len(re.findall(r"\[\d+\]", ptxt)) > 15 and not fig_hits:
                score -= 5.0
            if score > 0:
                fallback_pages.append((score, p_idx, bool(fig_hits), bool(tab_hits)))

    candidates = scored_pages if scored_pages else fallback_pages
    candidates.sort(key=lambda t: (-t[0], t[1]))
    chosen: list[int] = []
    # Prefer at least one table page if present and budget >= 2
    tab_only = [p for _, p, has_f, has_t in candidates if has_t and not has_f]
    if max_fig_pages >= 2 and tab_only:
        chosen.append(tab_only[0])
    for _, p, _, _ in candidates:
        if len(chosen) >= max_fig_pages:
            break
        if p not in chosen:
            chosen.append(p)
    chosen.sort()
    stats["figure_pages"] = chosen

    # Render chosen pages with pdftoppm
    if chosen and shutil.which("pdftoppm"):
        fig_dir = paper_dir / "figures"
        fig_dir.mkdir(parents=True, exist_ok=True)
        for p_num in chosen:
            prefix = fig_dir / f"page_{p_num:03d}"
            png_path = fig_dir / f"page_{p_num:03d}.png"
            if not png_path.exists():
                subprocess.run(
                    [
                        "pdftoppm",
                        "-png",
                        "-r",
                        str(dpi),
                        "-f",
                        str(p_num),
                        "-l",
                        str(p_num),
                        "-singlefile",
                        str(pdf_path),
                        str(prefix),
                    ],
                    capture_output=True,
                    text=True,
                )
            if png_path.exists():
                stats["rendered_images"].append(str(png_path.relative_to(paper_dir.parent.parent)))

    return stats


def write_corpus_index(corpus_dir: Path, records: list[dict[str, Any]]) -> None:
    lines = [
        "# Prepared Authoritative Literature Corpus Index",
        "",
        f"- **Total papers**: {len(records)}",
        f"- **Corpus directory**: `{corpus_dir}`",
        "",
        "| ID | Source | Title | Year / Venue | Pages | `.tex` | Thm/Lem (`[...]` titles) | Captions (med/max chars) | Rendered Figure Pages |",
        "| :--- | :--- | :--- | :--- | ---: | :---: | :--- | :--- | :--- |",
    ]
    for r in records:
        pid = r["id"]
        meta = r.get("meta") or {}
        title = (meta.get("title") or r.get("pdf_stats", {}).get("pdf_title") or pid).replace("|", "/")
        if len(title) > 70:
            title = title[:67] + "..."
        year = str(r.get("pub_year") or meta.get("published", "")[:4])
        yr_venue = " / ".join(x for x in [year, meta.get("journal_ref", "")] if x) or r.get("arxiv_id") or "local"
        pdf_s = r.get("pdf_stats") or {}
        tex_s = r.get("tex_stats") or {}
        has_tex = "yes" if tex_s else "no"
        thm_col = f"{tex_s.get('theorem_total', 0)} ({tex_s.get('theorem_opt_titles', 0)})" if tex_s else "-"
        cap_col = (
            f"{tex_s.get('caption_median_chars', 0)} / {tex_s.get('caption_max_chars', 0)}"
            if tex_s and tex_s.get("caption_count", 0) > 0
            else "-"
        )
        figs = ", ".join(f"p.{p}" for p in pdf_s.get("figure_pages", [])) or "-"
        src_label = f"arXiv:{r['arxiv_id']}" if r.get("source_type") == "arxiv" else "local"
        lines.append(
            f"| `{pid}` | {src_label} | {title} | {yr_venue} | {pdf_s.get('pages', 0)} | {has_tex} | {thm_col} | {cap_col} | {figs} |"
        )

    lines += ["", "## Per-Paper Files (relative to corpus root)"]
    for r in records:
        pid = r["id"]
        meta = r.get("meta") or {}
        lines.append(f"\n### `{pid}` — {meta.get('title') or pid}")
        if meta.get("authors"):
            authors = ", ".join(meta["authors"][:6]) + (" et al." if len(meta["authors"]) > 6 else "")
            lines.append(f"- **Authors**: {authors}")
        if meta.get("journal_ref"):
            lines.append(f"- **Journal ref**: {meta['journal_ref']}")
        if r.get("tex_excerpt"):
            lines.append(f"- **LaTeX structural digest**: `{r['tex_excerpt']}`")
        if r.get("text_file"):
            lines.append(f"- **Extracted PDF text**: `{r['text_file']}`")
        imgs = (r.get("pdf_stats") or {}).get("rendered_images") or []
        if imgs:
            lines.append("- **Rendered figure/table pages**: " + ", ".join(f"`{im}`" for im in imgs))
        if r.get("notes"):
            lines.append("- **Notes**: " + "; ".join(r["notes"]))

    (corpus_dir / "CORPUS_INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Prepare authoritative literature corpus for AGY + Codex co-study.")
    ap.add_argument("--search", help="Search arXiv metadata only (unless --out is also provided with --download)")
    ap.add_argument("--journal", type=str.lower, choices=sorted([*JOURNAL_PRESETS, "math-comp", "inverse-problems"]),
                    help="Discover confirmed published/accepted papers for a journal preset")
    ap.add_argument("--years", default="2024-2026", help="Publication year window for --journal discovery (default: 2024-2026)")
    ap.add_argument("--topic", default="", help="Optional subfield keyword query (comma or OR separated) paired with --journal")
    ap.add_argument("--no-stratify", action="store_true", help="Disable year stratification for --journal discovery")
    ap.add_argument("--max-results", type=int, default=8, help="Max arXiv search / journal discovery results (default: 8)")
    ap.add_argument("--download", action="store_true", help="When used with --search/--journal and --out, download discovered papers")
    ap.add_argument("--out", help="Benchmark root directory (creates <out>/corpus/)")
    ap.add_argument("--arxiv", nargs="*", default=[], help="arXiv IDs or URLs to fetch (.tex + PDF)")
    ap.add_argument("--local", nargs="*", default=[], help="Local PDF files, .tex files, or directories to ingest")
    ap.add_argument("--max-fig-pages", type=int, default=4, help="Max rendered figure/table PNG pages per paper (default: 4; set 0 to skip PNG rendering)")
    ap.add_argument("--skip-pdf", action="store_true", help="Skip PDF download for fast TeX-only macro profiling")
    ap.add_argument("--dpi", type=int, default=150, help="PNG render DPI for figure pages (default: 150)")
    ap.add_argument("--force", action="store_true", help="Re-download existing artifacts")
    ap.add_argument("--offline", action="store_true", help="Only use local Inverse Problems/JCP/SIAP/SINUM/Math. Comp. libraries and --local inputs")
    ap.add_argument("--json", action="store_true", help="Print JSON output for --search / --journal discovery")
    args = ap.parse_args()
    if args.journal == "math-comp":
        args.journal = "mcomp"
    elif args.journal == "inverse-problems":
        args.journal = "ip"

    if args.offline and (args.force or args.search or args.journal not in (None, *LOCAL_JOURNALS)):
        ap.error("--offline supports --journal sinum/siap/mcomp/jcp/ip, --arxiv and --local without --force")
    if args.max_results < 1:
        ap.error("--max-results must be positive")
    libraries = {journal: journal_library(journal) for journal in LOCAL_JOURNALS}
    requested = [normalize_arxiv_id(x) for x in args.arxiv if x.strip()]
    baseline = {}
    cached = {}
    if not args.force:
        # Bare --arxiv requests can reuse any archive. A venue search stays isolated.
        for journal, root in libraries.items():
            if args.journal == journal or (not args.journal and requested):
                baseline.update(local_journal_papers(root, journal))
                cached.update(revision_sources(root, journal, requested))
        cached.update(baseline)
    # Never substitute a different revision for an explicitly versioned request.
    aliases = {re.sub(r"v\d+$", "", aid): aid for aid, (_, src) in cached.items() if src.name != "v1"}
    arxiv_ids = list(dict.fromkeys(aliases.get(aid, aid) for aid in requested))
    if args.offline:
        missing = [aid for aid in arxiv_ids if aid not in cached]
        if missing:
            ap.error(f"Not in local journal library: {', '.join(missing)}")
    pre_meta_map: dict[str, dict[str, Any]] = {}

    if args.journal:
        hits = []
        if args.journal in libraries:
            local = local_journal_hits(baseline, args.journal, args.years, args.topic)
            hits = select_papers(local, args.max_results, not args.no_stratify)
            print(f"{args.journal.upper()} library: {len(hits)} local matches ({libraries[args.journal]})", file=sys.stderr)
        if len(hits) < args.max_results and not args.offline:
            remote = discover_verified_journal_papers(
                args.journal, args.years, args.topic, args.max_results, not args.no_stratify,
            )
            seen = {re.sub(r"v\d+$", "", h["arxiv_id"]) for h in hits}
            hits.extend(h for h in remote if re.sub(r"v\d+$", "", h["arxiv_id"]) not in seen)
            hits = hits[:args.max_results]
        if args.json and not (args.download and args.out):
            print(json.dumps(hits, indent=2, ensure_ascii=False))
            return 0
        jname = JOURNAL_PRESETS[args.journal]["display"]
        topic_lbl = f" | topic=`{args.topic}`" if args.topic.strip() else ""
        print(f"# Verified {jname} Papers ({len(hits)} hits, years={args.years}{topic_lbl})\n")
        print("| arXiv ID | Year | Journal Ref / Comment | Title | Authors |")
        print("| :--- | ---: | :--- | :--- | :--- |")
        for h in hits:
            auth = ", ".join(h["authors"][:3]) + (" et al." if len(h["authors"]) > 3 else "")
            ref_lbl = (h["journal_ref"] or h.get("comment") or "-").replace("|", "/")
            if not h.get("doi") or h["doi"] not in ref_lbl:
                ref_lbl = ref_lbl[:60]
            print(
                f"| `{h['arxiv_id']}` | {h.get('pub_year', '-')} | {ref_lbl} | "
                f"{h['title'].replace('|', '/')} | {auth} |"
            )
        if not (args.download and args.out):
            return 0
        for h in hits:
            if h["arxiv_id"] not in arxiv_ids:
                arxiv_ids.append(h["arxiv_id"])
            pre_meta_map[h["arxiv_id"]] = h

    elif args.search:
        hits = search_arxiv(args.search, args.max_results)
        if args.json and not (args.download and args.out):
            print(json.dumps(hits, indent=2, ensure_ascii=False))
            return 0
        print(f"# arXiv Search Results ({len(hits)} hits for `{args.search}`)\n")
        print("| arXiv ID | Date | Cat | Journal Ref | Title | Authors |")
        print("| :--- | :--- | :--- | :--- | :--- | :--- |")
        for h in hits:
            auth = ", ".join(h["authors"][:3]) + (" et al." if len(h["authors"]) > 3 else "")
            print(
                f"| `{h['arxiv_id']}` | {h['published']} | `{h['primary_category']}` | "
                f"{h['journal_ref'] or '-'} | {h['title'].replace('|', '/')} | {auth} |"
            )
        if not (args.download and args.out):
            return 0
        for h in hits:
            if h["arxiv_id"] not in arxiv_ids:
                arxiv_ids.append(h["arxiv_id"])
            pre_meta_map[h["arxiv_id"]] = h

    if not args.out:
        ap.error("--out is required unless running --search or --journal discovery only")
    if not arxiv_ids and not args.local:
        if args.offline and args.journal:
            ap.error(f"No matching papers in local {args.journal.upper()} library")
        ap.error("Provide at least one --arxiv ID, --local path, or --search/--journal with --download")

    out_root = Path(args.out).expanduser().resolve()
    if any(root == out_root or root in out_root.parents for root in libraries.values()):
        ap.error("Choose a working directory outside the read-only journal libraries")
    corpus_dir = out_root / "corpus"
    papers_dir = corpus_dir / "papers"
    papers_dir.mkdir(parents=True, exist_ok=True)

    records: list[dict[str, Any]] = []
    idx = 0

    for aid in arxiv_ids:
        idx += 1
        pid = f"P{idx}"
        slug = re.sub(r"[^A-Za-z0-9._-]+", "_", aid)
        pdir = papers_dir / f"{pid}_{slug}"
        pdir.mkdir(parents=True, exist_ok=True)
        pre_m = pre_meta_map.get(aid)
        if aid in cached:
            print(f"[{pid}] Reusing local arXiv:{aid}", file=sys.stderr)
            pre_m, source = cached[aid]
            rec = reuse_local_paper(pre_m, source, pdir, args.skip_pdf)
        else:
            print(f"[{pid}] Fetching arXiv:{aid} ...", file=sys.stderr)
            rec = download_arxiv_artifacts(aid, pdir, force=args.force, skip_pdf=args.skip_pdf, pre_meta=pre_m)
        rec["id"] = pid
        if pre_m and pre_m.get("pub_year"):
            rec["pub_year"] = pre_m["pub_year"]
        rec["dir"] = str(pdir.relative_to(corpus_dir))
        if rec.get("tex_downloaded"):
            tex_md = pdir / "tex_excerpt.md"
            rec["tex_stats"] = analyze_tex(pdir / "tex_src", tex_md)
            if tex_md.exists():
                rec["tex_excerpt"] = str(tex_md.relative_to(corpus_dir))
        if rec.get("pdf_downloaded"):
            rec["pdf_stats"] = analyze_pdf(pdir / "paper.pdf", pdir, max_fig_pages=args.max_fig_pages, dpi=args.dpi)
            if (pdir / "text.txt").exists():
                rec["text_file"] = str((pdir / "text.txt").relative_to(corpus_dir))
        records.append(rec)

    for loc in args.local:
        idx += 1
        pid = f"P{idx}"
        src_p = Path(loc).expanduser()
        slug = re.sub(r"[^A-Za-z0-9._-]+", "_", src_p.stem)[:40] or "local"
        pdir = papers_dir / f"{pid}_{slug}"
        pdir.mkdir(parents=True, exist_ok=True)
        print(f"[{pid}] Ingesting local:{src_p} ...", file=sys.stderr)
        rec = ingest_local_source(src_p, pdir)
        rec["id"] = pid
        rec["dir"] = str(pdir.relative_to(corpus_dir))
        if rec.get("tex_downloaded"):
            tex_md = pdir / "tex_excerpt.md"
            rec["tex_stats"] = analyze_tex(pdir / "tex_src", tex_md)
            if tex_md.exists():
                rec["tex_excerpt"] = str(tex_md.relative_to(corpus_dir))
        if rec.get("pdf_downloaded"):
            rec["pdf_stats"] = analyze_pdf(pdir / "paper.pdf", pdir, max_fig_pages=args.max_fig_pages, dpi=args.dpi)
            if (pdir / "text.txt").exists():
                rec["text_file"] = str((pdir / "text.txt").relative_to(corpus_dir))
        records.append(rec)

    manifest = {
        "schema_version": 1,
        "corpus_dir": str(corpus_dir),
        "paper_count": len(records),
        "papers": records,
    }
    (corpus_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    write_corpus_index(corpus_dir, records)

    print(f"Prepared corpus at {corpus_dir} ({len(records)} paper(s)).")
    print(f"Index: {corpus_dir / 'CORPUS_INDEX.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
