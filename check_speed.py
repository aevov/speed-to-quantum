#!/usr/bin/env python3
"""check_speed.py — the gate for the Speed to Quantum record.

What this gate grades is sentences, not systems, so two of its cells read the estate's own repositories
rather than this tree. CENSUS re-runs the rate-vocabulary search across the twelve pinned lanes and compares
the counts to papers/01 §2's table. PROVENANCE re-reads the script that prints the estate's 1.35 ms figure,
recomputes the product from the constants in that file, and re-counts the sites the figure appears at. If
either drifts, this record's figures are stale and the gate says so.

Every offline cell has at least one mutation in MUTANTS that breaks exactly that thing, and a cell with two
independent checks carries two: ANCHORS grades a moved line number and a quotation the cited line does not hold,
UNEARNED an unanchored `graded` row and an advantage sentence, PROVENANCE a quoted code line and the propagation
count, CENSUS a lane row and the Total row. `--selftest` copies the tree into a temporary directory outside the
record, applies one mutation to the copy, and requires the named finding from the cell that owns it. It also
counts the table, so an offline cell left without a mutation fails there rather than after a publication. A
finding from a cell the row does not own is a failure, except for the cells a row declares as collateral: the
PINS row corrupts the substrate every anchor is resolved through, so PROVENANCE, CENSUS and ANCHORS legitimately
report drift with it.

Bars are read out of the record and not typed here. The condition ids, the census patterns and per-lane
counts, the eight figure anchors and their quotations, the nine propagation sites, the pin table, the prior-art
rows and the licence's year list are parsed from README.md, CONDITIONS.md, STATUS.md, LICENSE, CITATION.bib and
papers/, so a figure that moves in the record moves the bar with it instead of leaving a stale literal in this
file. Where a bar could not be derived it is named at its point of use.

Modes
  python3 check_speed.py                  offline cells, resolving anchors at the commits in README §11
  python3 check_speed.py --estate DIR     resolve anchors against a directory other than the record's parent
  python3 check_speed.py --net            re-resolve the DOIs and blob routes; fetched bytes stay in memory
  python3 check_speed.py --manifest       print the path, byte length and sha256 of every file
  python3 check_speed.py --selftest       mutate a copy and require each cell's named finding
  python3 check_speed.py --strict         a named skip becomes a failure
  python3 check_speed.py --root DIR       grade a directory other than this one

Cells
  FILES ROWS LABELS UNEARNED PROVENANCE CENSUS ANCHORS PINS DATES CITATION LICENSE PRIOR BOUNDARY
  grade the tree as one artefact.
  NET re-reads the DOIs and the pinned blob routes; it prints a named skip without --net rather than
  passing silently.

Exclusions are named, not silent. BOUNDARY scans the document files and not this file, because this file
carries the privacy patterns, the banned words and the overclaim strings as literals; --manifest prints that
exclusion with every run.
"""
import datetime
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
P01 = "papers/01-what-a-speed-claim-is.md"
P02 = "papers/02-prior-art.md"
DOCS = ["README.md", "CONDITIONS.md", "STATUS.md", P01, P02]
OTHER = ["CITATION.bib", "LICENSE"]
CHECKER = "check_speed.py"
FILES = DOCS + OTHER + [CHECKER]
SCANNED = DOCS + OTHER
DIR_EXCLUDE = {".git", "__pycache__", "build", "work"}

CELLS = ("FILES", "ROWS", "LABELS", "UNEARNED", "PROVENANCE", "CENSUS", "ANCHORS", "PINS",
         "DATES", "CITATION", "LICENSE", "PRIOR", "BOUNDARY", "NET")
OFFLINE = CELLS[:-1]
NET_TIMEOUT = 30

DESIGNATION = "2026-12-18"
ORCID = "0009-0002-9146-2587"
AUTHOR = "Babatope Afolabi"
REPO = "speed-to-quantum"
COND_LABELS = ("Statement", "Derivation", "Threshold", "Separating test", "Falsifier", "Status")
# The four status labels are read out of STATUS.md's own preamble rather than typed here. The capture runs
# from the sentence that names them to the end of its paragraph, and the label set is the single-word
# backticked tokens inside it, so a filename like `check_speed.py` in the same paragraph is not a label.
LABEL_SOURCE_RE = re.compile(r"estate's four:(.*?)\n\s*\n", re.DOTALL)
LABEL_TOKEN_RE = re.compile(r"`([a-z]+)`")
# The one CITATION.bib entry that describes this record. The rest are third-party or estate entries and
# carry their own authors and dates, so the author, orcid and date bars apply to this entry only.
SELF_ENTRY = "afolabi2026speed"
# A 7-hex token that stands alone is read as a possible commit. The flanking assertions keep a scientific
# notation such as 5.4258e50 out of the set: its hex-looking run is inside a number, not a sha.
HEX7_RE = re.compile(r"(?<![A-Za-z0-9._])([0-9a-f]{7})(?![A-Za-z0-9._])")
# A 7-hex token that sits in a bibliographic identifier field is a DOI or article number, not a sha.
BIB_FIELD_RE = re.compile(r"^\s*(?:pages|article|eid|volume|number|issue|isbn|issn|doi)\s*=", re.MULTILINE)
NEG_WORDS = ("not", "no", "never", "without", "unless", "deny", "denies", "refuse", "refuses",
             "cannot", "dispute", "disputes", "ceiling", "bound", "limit", "nothing", "nobody")

# Advantage sentences this designation exists to refuse. None may appear anywhere in the documents; the
# mutant for UNEARNED inserts one and requires the cell to report it.
OVERCLAIM = (
    "faster than a binary carrier",
    "faster than a classical computer",
    "twenty levels make it faster",
    "more levels make it quicker",
    "no system can surpass",
    "unsurpassable speed",
    "unbounded speed of computation",
    "instantaneous computation",
)

# Idioms and figurative description, per the owner's standing rule of 2026-11-09, extended 2026-12-07 and
# 2026-12-12: name the check, the quantity or the file instead.
BANNED_CASE_SENSITIVE = ("arm", "arms", "leg", "legs", "backbone", "muscle", "head", "heads", "head:",
                         "tooth", "teeth", "bed", "sits", "seats", "shoulder", "spine", "heart of", "flesh")
BANNED_PHRASES = ("hand off", "hands off", "wire up", "wired up", "ballpark", "kill two birds",
                  "load-bearing", "low-hanging", "boils down", "in a nutshell", "rests on", "hangs on",
                  "stands or falls", "not a bug", "smoking gun")

PRIVACY_PATTERNS = (
    ("coordinate pair", re.compile(r"[+-]?\b\d{1,3}\.\d{4,}\s*,\s*[+-]?\b\d{1,3}\.\d{4,}\b")),
    ("degree mark", re.compile(r"\d+(?:\.\d+)?\s*°\s*[NSWE]\b")),
    ("telephone number", re.compile(r"\+\d{1,3}[\s.-]?\(?\d{2,4}\)?[\s.-]?\d{3,4}[\s.-]?\d{3,4}")),
    ("telephone number, bare", re.compile(r"\b\d{3}[-.]\d{3}[-.]\d{4}\b")),
    ("street address", re.compile(
        r"\b\d{2,5}\s+[A-Z][a-z]+\s+(?:Street|St\.|Avenue|Ave\.|Road|Rd\.|Lane|Boulevard|Way)\b")),
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}\b")),
    ("absolute home path", re.compile(r"/home/[A-Za-z0-9._-]+/")),
)
OFFERING_PATTERNS = (
    ("currency value", re.compile(r"[$€]\s*\d|\d[\d,.]*\s*(?:USD|EUR|GBP)\b")),
    ("recurring price", re.compile(r"\b\d+\s*(?:per month|per year|a month|a year)\b")),
    ("offer", re.compile(r"\b(?:buy now|subscribe|free trial|% off|discount|licence for)\b", re.IGNORECASE)),
)
# Unpublished scratch. `work/` holds the dated raw reads behind papers/01 and is not committed, so no
# published sentence may point a reader at it. The lookbehind keeps `framework/` from matching.
SCRATCH_RE = re.compile(r"(?<![A-Za-z0-9_.-])work/[A-Za-z0-9_.-]+")
# Dollar-delimited quantity spans. The record writes units inside TeX math ($1.35ms$, $40Hz$), and the money
# scan must not read those as prices. The opening delimiter has to be followed by a digit or a decimal point,
# so a price written as `$5.00` in prose is not stripped and still reads as currency.
MATH_PAIR_RE = re.compile(r"\$(?=[\d.])[^$\n]*\$")
MARKER_RE = re.compile(r"\b(TODO|FIXME|XXX|TKTK)\b")

CITATION_RE = re.compile(r"`([A-Za-z0-9_./-]+(?:\.md|\.py|\.bib|\.txt|\.json|\.auf|\.ts|\.js)):(\d+)(?:-(\d+))?`")
BLOB_RE = re.compile(r"github\.com/aevov/([A-Za-z0-9._-]+)/blob/([0-9a-f]{40})/([^)\s#]+)")
# A handle route. `10.` is required because Elsevier article numbers embed parentheses — S0167-2789(98)00054-2
# — and a route that stops at the first closing bracket truncates the handle into a string no entry can match.
DOI_RE = re.compile(r"doi\.org/(10\.[^\s`<>\]|]+)")
BIB_KEY_RE = re.compile(r"`([a-z][a-z0-9_]*_19\d\d|[a-z][a-z0-9_]*_20\d\d)`")
SUPER = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉", "01234567890123456789")


# ---------------------------------------------------------------- helpers

def read(root, name):
    with open(os.path.join(root, name), encoding="utf-8") as fh:
        return fh.read()


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def clean_doi(raw):
    """Trim the markdown link's closing bracket and sentence punctuation off a captured handle."""
    d = raw
    while d.endswith(")") and d.count("(") < d.count(")"):
        d = d[:-1]
    return d.rstrip(".,;:")


def doi_handles(text):
    return {clean_doi(m.group(1)) for m in DOI_RE.finditer(text)}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def cells_of(line):
    """Split a markdown table row on unescaped pipes. F-8's figure cell quotes a table row of its own, whose
    pipes are written `\\|`, so a plain split would shift every later column."""
    parts = re.split(r"(?<!\\)\|", line.strip().strip("|"))
    return [c.strip() for c in parts]


def tables(lines):
    i, n = 0, len(lines)
    while i < n:
        if lines[i].startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|$", lines[i + 1]):
            header = cells_of(lines[i])
            body = []
            j = i + 2
            while j < n and lines[j].startswith("|"):
                body.append(cells_of(lines[j]))
                j += 1
            yield header, body
            i = j
        else:
            i += 1


def section(text, prefix):
    lines = text.split("\n")
    start = level = None
    for i, line in enumerate(lines):
        m = re.match(r"^(#{2,4})\s+(.*)$", line)
        if m and m.group(2).startswith(prefix):
            start, level = i, len(m.group(1))
            break
    if start is None:
        return None
    out = []
    for line in lines[start + 1:]:
        m = re.match(r"^(#{2,4})\s+", line)
        if m and len(m.group(1)) <= level:
            break
        out.append(line)
    return out


def listed_files(root):
    out = []
    for base, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in DIR_EXCLUDE)
        for name in sorted(names):
            rel = os.path.relpath(os.path.join(base, name), root)
            if rel.startswith("."):
                continue
            out.append(rel)
    return out


def estate_root(ctx):
    return ctx.get("estate") or os.path.abspath(os.path.join(HERE, os.pardir))


def git(checkout, *args):
    """(returncode, stdout) for one read of an estate checkout. stderr is dropped: a missing ref is a
    row in a cell, not a message on the console."""
    try:
        proc = subprocess.run(["git", "-C", checkout] + list(args), stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL, timeout=60)
    except Exception:  # noqa: BLE001 — an unreadable checkout is named by the caller's finding
        return None, ""
    return proc.returncode, proc.stdout.decode("utf-8", "replace")


def pin_table(root):
    """README §11's pin table as [(label, head, 40-hex)]. The table is selected by its first column being
    headed `Repository`; the file inventory's first column is headed `File`, so the two cannot be confused."""
    out = []
    for header, body in tables(section(read(root, "README.md"), "11.") or []):
        if header and header[0].strip().strip("`") == "Repository":
            for row in body:
                sha = re.search(r"`([0-9a-f]{40})`", " ".join(row))
                if sha:
                    out.append((row[0], row[1].strip().strip("`"), sha.group(1)))
    return out


def pin_commits(root):
    return sorted({sha for _label, _head, sha in pin_table(root)})


def heads(root):
    """The citation prefixes the record is allowed to use, read from §11 rather than typed here."""
    return {head for _label, head, _sha in pin_table(root)}


def pin_of(root, head):
    for _label, h, sha in pin_table(root):
        if h == head:
            return sha
    return None


def show_lines(root, head, rel, ctx):
    """The pinned file's lines, read at the commit README §11 stamps for that prefix."""
    sha = pin_of(root, head)
    if sha is None:
        return None
    checkout = os.path.join(estate_root(ctx), head)
    if not os.path.isdir(checkout):
        return None
    rc, out = git(checkout, "show", "%s:%s" % (sha, rel))
    if rc != 0:
        return None
    return out.split("\n")


def strip_marks(text):
    """Remove the record's own markup so a quotation can be compared to a pinned line."""
    t = text.replace("\\|", "|")
    t = re.sub(r"[`*_]", "", t)
    t = t.replace("$", "").translate(SUPER)
    return norm(t)


def quote_spans(text):
    """Every double-quoted or backticked span in a table cell. Spans are the record's verbatim claims;
    unquoted words in the same cell are its own description and are not graded as quotations."""
    out = []
    for m in re.finditer(r'"([^"]{6,})"', text):
        out.append(m.group(1))
    for m in re.finditer(r"`([^`\n]{6,})`", text):
        if "." not in m.group(1) and ":" not in m.group(1):
            out.append(m.group(1))
    return out


def tokens(quote):
    body = strip_marks(quote)
    parts = re.split(r"[…]| \.\.\. ", body)
    toks = []
    for part in parts:
        for w in re.split(r"[^0-9A-Za-zµ²³⁄\.\-/=+]+", part):
            w = w.strip(" .,;:()[]{}|")
            if len(w) >= 4 or re.search(r"\d", w):
                toks.append(w.lower())
    return toks


def carried(line, quote):
    line_n = strip_marks(line).lower()
    toks = tokens(quote)
    return bool(toks) and all(t in line_n for t in toks)


def spans_carried(line, cell):
    """Grade a cell's verbatim claims — its quoted spans — against the cited line. Unquoted words in the same
    cell are the record's description of that line, not a quotation from it, so requiring them would fail a
    correct citation (F-1's "1.35" is computed by the cited script, not printed on its line) and pass a wrong
    one (README §7's "the record" is prose, not part of the thermics line it cites)."""
    spans = quote_spans(cell)
    return bool(spans) and all(carried(line, span) for span in spans)


# ---------------------------------------------------------------- cells

def cell_files(root):
    findings = []
    for name in FILES:
        if not os.path.isfile(os.path.join(root, name)):
            findings.append("missing from the tree: %s" % name)
    on_disk = set(listed_files(root)) - {CHECKER}
    listed = set()
    for header, body in tables(section(read(root, "README.md"), "11.") or []):
        if header and header[0].strip().strip("`") == "File":
            for row in body:
                m = re.match(r"`([^`]+)`", row[0])
                if m:
                    listed.add(m.group(1))
    if not listed:
        findings.append("README §11 carries no file inventory table")
        return findings, []
    for name in sorted(listed):
        if name not in on_disk and name != CHECKER:
            findings.append("README §11 lists %s, which the tree does not hold" % name)
    for name in sorted(on_disk - listed):
        findings.append("%s is in the tree but not in README §11's inventory" % name)
    # README §11 prints the gate's own two counts, so it is graded against the tables in this file rather than
    # left as a figure that goes stale the next time a cell or a mutant is added.
    m = re.search(r"(\d+) cells, with (\d+) mutations", read(root, "README.md"))
    if m is None:
        findings.append("README §11 no longer states the cell and mutation counts the gate runs")
    else:
        if int(m.group(1)) != len(CELLS):
            findings.append("README §11 states %s cells; CELLS holds %d" % (m.group(1), len(CELLS)))
        if int(m.group(2)) != len(MUTANTS):
            findings.append("README §11 states %s mutations; MUTANTS holds %d" % (m.group(2), len(MUTANTS)))
    return findings, []


def condition_ids(root):
    ids = re.findall(r"^## (S-\d) ", read(root, "CONDITIONS.md"), re.MULTILINE)
    return ids


def cell_rows(root):
    findings = []
    ids = condition_ids(root)
    if not ids:
        return ["CONDITIONS.md carries no `## S-n` condition heading"], []
    cond = read(root, "CONDITIONS.md")
    for cid in ids:
        body = section(cond, cid + " ")
        if body is None:
            findings.append("CONDITIONS.md %s has no readable section" % cid)
            continue
        text = "\n".join(body)
        for label in COND_LABELS:
            if not re.search(r"^%s\." % re.escape(label), text, re.MULTILINE):
                findings.append("%s is missing its %s block" % (cid, label))
    status = read(root, "STATUS.md")
    s1 = section(status, "1.") or []
    seen = []
    for header, body in tables(s1):
        if header and header[0].strip().strip("`") == "Row":
            seen = [r[0].strip().strip("`") for r in body]
    if sorted(seen) != sorted(ids):
        findings.append("STATUS.md §1 rows read %s; CONDITIONS.md headings read %s"
                        % (", ".join(seen) or "nothing", ", ".join(ids)))
    for cid in ids:
        cost = re.search(r"^\| %s \|" % re.escape(cid), cond, re.MULTILINE)
        if not cost:
            findings.append("CONDITIONS.md's failure-cost table carries no row for %s" % cid)
    return findings, []


def allowed_labels(root):
    m = LABEL_SOURCE_RE.search(read(root, "STATUS.md"))
    if not m:
        return set()
    return set(LABEL_TOKEN_RE.findall(m.group(1)))


def label_of(value):
    v = value.strip().strip("`").lower()
    m = re.match(r"^([a-z]+)", v)
    return m.group(1) if m else v


def cell_labels(root):
    findings = []
    allowed = allowed_labels(root)
    if len(allowed) != 4:
        return ["STATUS.md's preamble does not list four estate labels (read %d)" % len(allowed)], []
    checked = 0
    for header, body in tables(read(root, "STATUS.md").split("\n")):
        if not header or "Status" not in header:
            continue
        idx = header.index("Status")
        for row in body:
            if len(row) <= idx:
                continue
            value = row[idx]
            first = value.split(",")[0].split("—")[0].split(";")[0].split("(")[0]
            lab = label_of(first)
            if lab in ("the", "a", "an"):
                continue
            if lab not in allowed and lab not in ("published", "stated", "not"):
                findings.append("status value %r is not one of the estate's four labels" % value[:48])
            checked += 1
    cond = read(root, "CONDITIONS.md")
    for cid in condition_ids(root):
        body = section(cond, cid + " ") or []
        m = re.search(r"^Status\. `([a-z]+)`", "\n".join(body), re.MULTILINE)
        if not m:
            findings.append("%s's Status block does not open with a backticked label" % cid)
        elif m.group(1) not in allowed:
            findings.append("%s's status label %r is not one of the estate's four" % (cid, m.group(1)))
        else:
            checked += 1
    if checked < 12:
        findings.append("only %d status values were graded; STATUS.md and CONDITIONS.md together carry more"
                        % checked)
    return findings, []


def anchor_cells(root, ctx):
    """Every citation the record prints, external or local, resolved once and reused."""
    ok_heads = heads(root)
    out = []
    for doc in DOCS + ["LICENSE"]:
        text = read(root, doc)
        for m in CITATION_RE.finditer(text):
            path = m.group(1)
            head = path.split("/")[0]
            if head in ok_heads:
                out.append((doc, m.group(0), head, "/".join(path.split("/")[1:]),
                            int(m.group(2)), int(m.group(3) or m.group(2)), "external"))
            else:
                out.append((doc, m.group(0), None, path, int(m.group(2)),
                            int(m.group(3) or m.group(2)), "local"))
    return out


def figure_rows(root):
    """papers/01 §3's table as [(id, figure text, read anchor)]."""
    rows = []
    body = section(read(root, P01), "3.") or []
    for header, table in tables(body):
        if not header or header[0].strip().strip("`") != "ID":
            continue
        for row in table:
            if re.match(r"^F-\d$", row[0].strip().strip("`")):
                rows.append((row[0].strip().strip("`"), row[1], row[2]))
    return rows


def cell_unearned(root, ctx):
    findings = []
    status = read(root, "STATUS.md")
    graded = 0
    for header, body in tables(status.split("\n")):
        if not header or "Status" not in header or "Anchor" not in header:
            continue
        si, ai = header.index("Status"), header.index("Anchor")
        for row in body:
            if len(row) <= max(si, ai) or "graded" not in row[si]:
                continue
            graded += 1
            anchor = row[ai]
            has_file = bool(CITATION_RE.search(anchor))
            has_section = bool(re.search(r"papers/0\d[^,;]*§\d", anchor))
            has_read = bool(re.search(r"\b\d[\d,.]*\s+(lines|sites|figures|handles|rows|lanes)\b", anchor))
            has_gate = "check_speed.py" in anchor
            if not (has_file or has_section or (has_read and has_gate)):
                findings.append("a row reads graded with no file, section, count or gate anchor: %s"
                                % row[0].strip().strip("`"))
    if graded < 6:
        findings.append("only %d STATUS.md rows read graded; the register carries more" % graded)
    for doc in DOCS:
        text = read(root, doc)
        for phrase in OVERCLAIM:
            for m in re.finditer(re.escape(phrase), text, re.IGNORECASE):
                start = max(text.rfind(".", 0, m.start()), text.rfind("\n", 0, m.start()))
                end = min(len(text), m.end() + text[m.end():].find(".") + 1)
                if not any(w in text[start:end].lower() for w in NEG_WORDS):
                    findings.append("%s prints %r with no refusal word in the sentence" % (doc, phrase))
    p01 = norm(read(root, P01))
    for cid in condition_ids(root):
        if cid not in p01 and cid.replace("S-", "S-") not in p01:
            findings.append("papers/01 never mentions %s, so the condition has no evidence row" % cid)
    return findings, []


def provenance_spec(root):
    """papers/01 §4: the code block's printed lines and the propagation table's sites."""
    body = section(read(root, P01), "4.") or []
    text = "\n".join(body)
    block = re.search(r"```\n(.*?)\n```", text, re.DOTALL)
    printed = []
    if block:
        for line in block.group(1).split("\n"):
            m = re.match(r":(\d+)\s+(.*)$", line)
            if m:
                printed.append((int(m.group(1)), m.group(2).split("#", 1)[0].rstrip()))
    sites = []
    for header, table in tables(body):
        if header and header[0].strip().strip("`") == "Site":
            for row in table:
                m = CITATION_RE.search(row[0])
                if m:
                    sites.append((m.group(1), int(m.group(2)), row[1]))
    return printed, sites


def cell_provenance(root, ctx):
    findings = []
    printed, sites = provenance_spec(root)
    if not printed:
        return ["papers/01 §4 prints no `:NN <code>` lines to read back"], []
    rel = "qpu_optimizer.py"
    lines = show_lines(root, "auf", rel, ctx)
    if lines is None:
        return [("cannot read auf/%s at the commit README §11 stamps; the provenance read is "
                 "unreproducible" % rel)], []
    for num, code in printed:
        actual = lines[num - 1].strip() if 0 < num <= len(lines) else ""
        want = norm(code)
        got = norm(actual)
        if want and want not in got:
            findings.append("qpu_optimizer.py:%d reads %r; papers/01 §4 prints %r" % (num, got[:70], want[:70]))
    src = "\n".join(lines)
    base = re.search(r"raw_latency_ms\s*=\s*([\d.]+)", src)
    mults = [float(x) for x in re.findall(r"optimized_latency_ms\s*\*=\s*([\d.]+)", src)]
    sleeps = len(re.findall(r"time\.sleep\(", src))
    if not base:
        findings.append("qpu_optimizer.py carries no raw_latency_ms literal to recompute from")
    else:
        product = float(base.group(1))
        for factor in mults:
            product *= factor
        if abs(product - 1.35) > 1e-9:
            findings.append("recomputing the script gives %r, not the 1.35 the record publishes" % product)
        if ("45.0 × 0.1 × 0.3 = 1.35" not in norm(read(root, P01))):
            findings.append("papers/01 §4 does not state the product in the form 45.0 × 0.1 × 0.3 = 1.35")
        if len(mults) < 2:
            findings.append("the script carries %d multipliers, not the two the record reads" % len(mults))
    if sleeps < 3:
        findings.append("qpu_optimizer.py holds %d time.sleep calls; the record reads three" % sleeps)
    rc, out = git(os.path.join(estate_root(ctx), "auf"), "grep", "-In", "-E",
                  r"1\.35|0\.00135", pin_of(root, "auf"), "--")
    found = [] if rc not in (0, 1) else [l for l in out.split("\n") if l.strip()]
    if len(found) != len(sites):
        findings.append("the pinned tree carries %d sites for the figure; papers/01 §4 tabulates %d"
                        % (len(found), len(sites)))
    missing = []
    for path, num, quote in sites:
        head, rest = path.split("/", 1)
        slines = show_lines(root, head, rest, ctx)
        if slines is None or not (0 < num <= len(slines)):
            missing.append("%s:%d" % (path, num))
            continue
        if not spans_carried(slines[num - 1], quote):
            missing.append("%s:%d (quote not carried)" % (path, num))
    if missing:
        findings.append("propagation sites that do not read back: %s" % ", ".join(missing))
    return findings, []


def census_spec(root):
    """papers/01 §2: the published command, the three patterns, the per-lane table and its total row."""
    body = section(read(root, P01), "2.") or []
    text = "\n".join(body)
    cmd = re.search(r"git -C <lane> grep (-IicE) '([^']+)'", text)
    pat_b = re.search(r"[Pp]attern B is\s*\n?`([^`]+)`", text)
    pat_c = re.search(r"pattern C is the literal phrase\s*\n?`([^`]+)`", text)
    table = {}
    total = None
    for header, rows in tables(body):
        if not header or not header[0].startswith("Lane"):
            continue
        for row in rows:
            label = row[0].strip().strip("`*")
            nums = [int(x) for x in re.findall(r"\d+", " ".join(row[1:]))]
            if label.lower().startswith("total"):
                total = nums
            elif len(nums) >= 3:
                table[label] = tuple(nums[:3])
    return cmd, pat_b, pat_c, table, total


def grep_count(checkout, pin, mode, pattern, ctx):
    rc, out = git(checkout, "grep", "-Ii" + mode, pattern, pin, "--")
    if rc not in (0, 1):
        return None
    total = 0
    for line in out.split("\n"):
        if not line.strip():
            continue
        m = re.search(r":(\d+)$", line)
        if m:
            total += int(m.group(1))
    return total


def cell_census(root, ctx):
    findings = []
    cmd, pat_b, pat_c, table, total = census_spec(root)
    if not cmd or not pat_b or not pat_c or not table or not total:
        return ["papers/01 §2 does not publish the census command, both patterns and a per-lane table"], []
    pat_a = cmd.group(2)
    flags_a = cmd.group(1)
    if "c" not in flags_a:
        findings.append("the published census command does not count lines per file (-c)")
    root_dir = estate_root(ctx)
    read_totals = [0, 0, 0]
    missing_lanes = []
    for lane, want in sorted(table.items()):
        checkout = os.path.join(root_dir, lane)
        pin = pin_of(root, lane)
        if pin is None:
            missing_lanes.append("%s (no §11 row for this prefix)" % lane)
            continue
        if not os.path.isdir(checkout):
            missing_lanes.append("%s (no checkout)" % lane)
            continue
        got = [grep_count(checkout, pin, "cE", pat_a, ctx),
               grep_count(checkout, pin, "cE", pat_b.group(1), ctx),
               grep_count(checkout, pin, "cF", pat_c.group(1), ctx)]
        if any(g is None for g in got):
            missing_lanes.append("%s (grep unreadable)" % lane)
            continue
        for i in range(3):
            read_totals[i] += got[i]
            if got[i] != want[i]:
                findings.append("lane %s pattern %s reads %d, the table says %d"
                                % (lane, "ABC"[i], got[i], want[i]))
    if missing_lanes:
        findings.append("census lanes that could not be read: %s" % "; ".join(missing_lanes))
    if read_totals != list(total):
        findings.append("re-run totals A/B/C = %s, the published Total row reads %s"
                        % (read_totals, total))
    pinned = heads(root)
    unpinned = sorted(pinned - set(table))
    if unpinned:
        findings.append("README §11 pins %d prefixes and papers/01 §2 counts %d; uncounted: %s"
                        % (len(pinned), len(table), ", ".join(unpinned)))
    if total[2] != 0:
        findings.append("the census's pattern C total is %d, and the record's S-3 row reads 0" % total[2])
    return findings, []


def line_at(lines, num):
    """The cited line, or a marker when the pinned file does not reach it, so a finding can print the read
    without indexing past the end of it."""
    if lines and 0 < num <= len(lines):
        return lines[num - 1].strip()
    return "<no such line>"


def cell_anchors(root, ctx):
    findings = []
    skips = []
    unresolved = []
    graded = quoted = 0
    cache = {}
    root_dir = estate_root(ctx)
    if not os.path.isdir(os.path.join(root_dir, "auf")):
        skips.append(("ANCHORS", "no estate checkout at %s" % root_dir))
        return findings, skips
    for doc, cite, head, rel, start, end, kind in anchor_cells(root, ctx):
        if kind == "local":
            if not os.path.isfile(os.path.join(root, rel)):
                unresolved.append("%s %s (no such file in this record)" % (doc, cite))
                continue
            lines = read(root, rel).split("\n")
            if not (0 < start <= len(lines)) or not lines[start - 1].strip():
                unresolved.append("%s %s (line absent or empty in this record)" % (doc, cite))
                continue
            graded += 1
            continue
        checkout = os.path.join(root_dir, head)
        if not os.path.isdir(checkout):
            unresolved.append("%s %s (no checkout for %s)" % (doc, cite, head))
            continue
        if (head, rel) not in cache:
            cache[(head, rel)] = show_lines(root, head, rel, ctx)
        lines = cache[(head, rel)]
        if lines is None:
            unresolved.append("%s %s (no such file at the pinned commit)" % (doc, cite))
            continue
        for num in (start, end):
            if not (0 < num <= len(lines)) or not lines[num - 1].strip():
                findings.append("%s cites an empty or absent line at %s:%d, which the pinned commit "
                                "does not carry" % (doc, cite, num))
            else:
                graded += 1
    if unresolved:
        findings.append("citations that resolve to no line at a pinned commit: %s"
                        % "; ".join(sorted(set(unresolved))))
    # The verbatim claims: papers/01 §3's figure column and README §7's instrument column must be carried by
    # the line each cites, at the pin.
    for cid, figure, anchor in figure_rows(root):
        m = CITATION_RE.search(anchor)
        if not m:
            findings.append("figure %s cites no `path:line` anchor" % cid)
            continue
        head, rest = m.group(1).split("/", 1)
        lines = show_lines(root, head, rest.split(":")[0], ctx)
        if lines is None:
            continue
        num = int(m.group(2))
        if 0 < num <= len(lines) and spans_carried(lines[num - 1], figure):
            quoted += 1
        else:
            findings.append("figure %s prints %r; the cited line %s reads %r"
                            % (cid, figure[:60], m.group(0), line_at(lines, num)[:60]))
    posture = section(read(root, "README.md"), "7.") or []
    for header, body in tables(posture):
        if not header or header[0].strip().strip("`") != "Instrument":
            continue
        for row in body:
            m = CITATION_RE.search(row[0])
            quote = row[1] if len(row) > 1 else ""
            if not m or not quote.strip().startswith(("[", '"', "`")) and '"' not in quote:
                continue
            head, rest = m.group(1).split("/", 1)
            lines = show_lines(root, head, rest.split(":")[0], ctx)
            if lines is None:
                continue
            num = int(m.group(2))
            if 0 < num <= len(lines) and spans_carried(lines[num - 1], quote):
                quoted += 1
            else:
                findings.append("README §7 quotes %r against %s, which reads %r"
                                % (norm(re.sub(r'"', '', quote))[:56], m.group(0),
                                   line_at(lines, num)[:56]))
    if graded < 25:
        findings.append("only %d anchors resolved; the record cites more than that across README, "
                        "CONDITIONS and papers" % graded)
    if quoted < 12:
        findings.append("only %d quotations were read back into the cited line; the eight figures plus "
                        "the propagation sites and the posture table are more" % quoted)
    return findings, skips


def citation_heads(root):
    out = set()
    for _doc, _cite, head, _rel, _s, _e, kind in anchor_cells(root, ctx_root(root)):
        if kind == "external":
            out.add(head)
    return out


_CTX = {}


def ctx_root(root):
    return _CTX.setdefault("ctx", {})


def all_blob_routes(root):
    out = set()
    for doc in SCANNED:
        out |= set(BLOB_RE.findall(read(root, doc)))
    return sorted(out)


def cell_pins(root, ctx):
    findings = []
    rows = pin_table(root)
    commits = sorted({sha for _l, _h, sha in rows})
    if len(rows) < 8:
        findings.append("README §11 pins %d rows, expected at least 8" % len(rows))
    if len(commits) != len(rows):
        findings.append("README §11 repeats a commit across its %d rows" % len(rows))
    routes = all_blob_routes(root)
    for repo, sha, path in routes:
        if sha not in commits:
            findings.append("blob route for %s/%s uses %s, which README §11 does not pin"
                            % (repo, path, sha[:8]))
    used = {sha for _r, sha, _p in routes}
    # A pin is read if a blob route carries it, a `prefix/path:line` citation names it, or cell CENSUS greps
    # that lane at it. The census table is the only read of the four lanes that carry no citation.
    used_heads = citation_heads(root) | set(census_spec(root)[3])
    unused = ["%s (prefix %s)" % (sha[:8], head or "?")
              for _label, head, sha in rows if sha not in used and head not in used_heads]
    if unused:
        findings.append("README §11 pins commits nothing reads: %s" % ", ".join(unused))
    root_dir = estate_root(ctx)
    for label, head, sha in rows:
        checkout = os.path.join(root_dir, head)
        if not os.path.isdir(checkout):
            findings.append("README §11's row for %s has no checkout at %s" % (head, checkout))
            continue
        rc, _out = git(checkout, "cat-file", "-e", "%s^{commit}" % sha)
        if rc != 0:
            findings.append("README §11 pins %s for %s, which the checkout at %s does not hold"
                            % (sha[:8], head, head))
        rc, url = git(checkout, "remote", "get-url", "origin")
        names = re.findall(r"aevov/([A-Za-z0-9._-]+)", label)
        if url and names and not any(n.lower() in url.lower() for n in names):
            findings.append("README §11 names %s, whose checkout reads %s" % ("/".join(names), url.strip()))
    named = {r for r, _s, _p in routes}
    table = "\n".join(section(read(root, "README.md"), "11.") or [])
    for repo in sorted(named):
        if repo.lower() not in table.lower():
            findings.append("routes use repository %s, which README §11 does not name" % repo)
    bib = read(root, "CITATION.bib")
    exempt = set()
    for m in BIB_FIELD_RE.finditer(bib):
        exempt |= set(HEX7_RE.findall(bib[m.end():m.end() + 80].split("}")[0]))
    known = {c[:7] for c in commits} | exempt
    stray = [p for p in set(HEX7_RE.findall(bib)) if p not in known and not p.isdigit()]
    if stray:
        findings.append("CITATION.bib carries 7-hex tokens that are not README §11 pins: %s"
                        % ", ".join(sorted(stray)))
    return findings, []


def parse_row_date(text):
    t = norm(text).strip("`")
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        try:
            return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
    m = re.match(r"^(January|February|March|April|May|June|July|August|September|October|November|December)"
                 r" (\d{4})$", t)
    if m:
        month = list(calendar_months()).index(m.group(1)) + 1
        return datetime.date(int(m.group(2)), month, 1)
    return None


def calendar_months():
    return ("January", "February", "March", "April", "May", "June", "July", "August", "September",
            "October", "November", "December")


def cell_dates(root):
    findings = []
    bad = []
    for doc in SCANNED:
        for i, line in enumerate(read(root, doc).split("\n"), 1):
            for m in re.finditer(r"\b(20\d{2})-(\d{2})-(\d{2})\b", line):
                try:
                    datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
                except ValueError:
                    bad.append("%s:%d %s" % (doc, i, m.group(0)))
    if bad:
        findings.append("impossible dates printed: %s" % ", ".join(sorted(set(bad))))
    for doc in ("README.md", "LICENSE", "CITATION.bib"):
        if DESIGNATION not in read(root, doc):
            findings.append("%s does not carry the designation date %s" % (doc, DESIGNATION))
    chain = section(read(root, "README.md"), "6.") or []
    dates = []
    for header, body in tables(chain):
        if not header or "Date stated" not in header[0]:
            continue
        for row in body:
            d = parse_row_date(row[0])
            if d is None:
                findings.append("README §6 chain row %r carries a date this gate cannot parse" % row[0][:40])
            else:
                dates.append((d, row[0]))
    if len(dates) < 8:
        findings.append("README §6's chain carries %d dated rows, expected at least 8" % len(dates))
    out_of_order = [b[1] for a, b in zip(dates, dates[1:]) if a[0] > b[0]]
    if out_of_order:
        findings.append("README §6's chain is not in date order at: %s" % "; ".join(x[:34] for x in out_of_order))
    p01 = norm(read(root, P01))
    for needle in ("October 2023", "2026-01-28", "2026-02-01"):
        if needle not in p01 and needle not in "\n".join(chain):
            findings.append("papers/01 and README §6 both omit the chain date %s" % needle)
    return findings, []


def bib_entries(root):
    text = read(root, "CITATION.bib")
    out = {}
    for m in re.finditer(r"@(\w+)\{([^,]+),", text):
        kind, key = m.group(1).lower(), m.group(2).strip()
        depth, i = 1, m.end()
        while i < len(text) and depth:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        body = text[m.end():i]
        fields = {}
        for f in re.finditer(r"^\s*(\w+)\s*=\s*[{\"]?(.*?)[}\"]?\s*,?\s*$", body, re.MULTILINE | re.DOTALL):
            fields[f.group(1).lower()] = norm(f.group(2))
        out[key] = (kind, fields)
    return out


def cell_citation(root):
    findings = []
    entries = bib_entries(root)
    if SELF_ENTRY not in entries:
        return ["CITATION.bib carries no %s entry for this record" % SELF_ENTRY], []
    kind, fields = entries[SELF_ENTRY]
    if AUTHOR.split()[-1] not in fields.get("author", ""):
        findings.append("%s names %r, not the record's author" % (SELF_ENTRY, fields.get("author", "")))
    if ORCID not in " ".join(fields.values()):
        findings.append("%s omits the author's ORCID" % SELF_ENTRY)
    if DESIGNATION not in " ".join(fields.values()):
        findings.append("%s omits the designation date" % SELF_ENTRY)
    if REPO not in fields.get("howpublished", ""):
        findings.append("%s's howpublished does not route to this repository" % SELF_ENTRY)
    if "CC BY 4.0" not in " ".join(fields.values()):
        findings.append("%s does not name the licence the LICENSE §1 grants" % SELF_ENTRY)
    prose = " ".join(read(root, d) for d in DOCS)
    used = set(BIB_KEY_RE.findall(prose))
    missing = sorted(used - set(entries))
    if missing:
        findings.append("documents cite keys that CITATION.bib does not carry: %s" % ", ".join(missing))
    physics = {k for k, (_kind, f) in entries.items() if "doi" in f}
    p02 = read(root, P02)
    for key in sorted(physics):
        doi = entries[key][1]["doi"]
        # Handles are case-insensitive: Crossref registers 10.1109/FOCS.2016.81 and papers/02 routes the
        # lowercase form, so the comparison ignores case and the two printings still reconcile.
        if doi and doi.lower() not in p02.lower():
            findings.append("CITATION.bib key %s carries DOI %s, which papers/02 never prints"
                            % (key, doi))
    for key, (_kind, fields) in entries.items():
        if "NOTE-ONLY" in fields.get("note", "") and fields.get("doi"):
            findings.append("%s is marked NOTE-ONLY but carries a DOI: %s" % (key, fields["doi"]))
    handles = sorted(doi_handles(p02) - {"10.5281/zenodo.18407686"})
    bib_dois = {entries[k][1]["doi"] for k in physics}
    absent = [h for h in handles if h.lower() not in {d.lower() for d in bib_dois}]
    if absent:
        findings.append("papers/02 prints handles CITATION.bib carries no entry for: %s" % ", ".join(absent))
    return findings, []


def prior_rows(root):
    """papers/02 §2 and §3 as [(id, work, handle-cell)]."""
    text = read(root, P02)
    rows = []
    for prefix in ("2.", "3."):
        for header, body in tables(section(text, prefix) or []):
            if not header or header[0].strip().strip("`") != "ID":
                continue
            for row in body:
                if re.match(r"^P-\d+$", row[0].strip().strip("`")):
                    rows.append((row[0].strip().strip("`"), row))
    return rows


def published_condition_ids(text):
    """The condition ids a passage names, reading both `S-3` and the range form `S-1 to S-5` that LICENSE §4
    uses, so a licence that enumerates the set in one clause is not refused for its phrasing."""
    named = set(re.findall(r"\bS-(\d+)\b", text))
    out = set()
    for lo, hi in re.findall(r"\bS-(\d+)\s+to\s+S-(\d+)\b", text):
        if lo <= hi:
            out |= {"S-%d" % n for n in range(int(lo), int(hi) + 1)}
    out |= {"S-%s" % n for n in named}
    return out


def cell_license(root):
    findings = []
    lic = read(root, "LICENSE")
    for n in range(1, 7):
        if not re.search(r"^%d\. [A-Z]" % n, lic, re.MULTILINE):
            findings.append("LICENSE has no numbered section %d" % n)
    if lic.count("creativecommons.org/licenses/by/4.0") < 2:
        findings.append("LICENSE grants CC BY 4.0 to fewer than the two classes §1 and §2 name")
    if "trade secret" not in lic.lower():
        findings.append("LICENSE §3 does not state how the mechanisms are held")
    key = norm("The designation is licensable; no speed advantage is claimed by it.")
    if key not in norm(lic):
        findings.append("LICENSE does not carry the sentence README §10 names as this lane's own")
    attribution = norm("Babatope Afolabi")
    if attribution not in lic:
        findings.append("LICENSE §1 states no attribution form")
    if ORCID not in lic:
        findings.append("LICENSE omits the author's ORCID")
    if DESIGNATION not in lic:
        findings.append("LICENSE omits the designation date")
    years = set()
    for _pid, row in prior_rows(root):
        years |= set(re.findall(r"\b(19\d\d|20\d\d)\b", row[1]))
    sec4 = re.search(r"^4\. PRIOR ART\n(.*?)\n5\. ", lic, re.DOTALL | re.MULTILINE)
    if not sec4:
        findings.append("LICENSE §4 is missing, so the prior-art names have no home")
    else:
        missing_years = sorted(y for y in years if y not in sec4.group(1))
        if missing_years:
            findings.append("papers/02 dates rows to years LICENSE §4 does not name: %s"
                            % ", ".join(missing_years))
        named = published_condition_ids(sec4.group(1))
        for cid in condition_ids(root):
            if cid not in named:
                findings.append("LICENSE §4 does not publish %s as prior art" % cid)
    if "README.md §8" not in norm(lic):
        findings.append("LICENSE §3's non-claim sentence does not point at README §8")
    return findings, []


def cell_prior(root):
    findings = []
    rows = prior_rows(root)
    ids = [pid for pid, _r in rows]
    want = ["P-%d" % i for i in range(1, len(ids) + 1)]
    if ids != want:
        findings.append("papers/02 ids read %s, expected a gap-free P-1..P-%d"
                        % (", ".join(ids) or "nothing", len(ids)))
    resolved = 0
    for pid, row in rows:
        if len(row) < 5:
            findings.append("%s has %d cells; the table's shape changed" % (pid, len(row)))
            continue
        handle = row[2]
        if "not resolved" in handle:
            continue
        m = DOI_RE.search(handle)
        if not m:
            findings.append("%s carries a handle cell with no doi.org route: %r" % (pid, handle[:40]))
            continue
        resolved += 1
        for col in range(3, len(row)):
            if not row[col].strip():
                findings.append("%s leaves column %d empty" % (pid, col))
        if len(row) < 6 and pid.startswith("P-1") and int(pid[2:]) <= 13:
            findings.append("%s carries fewer than six columns; §2 rows state what may not be said" % pid)
    sec5 = section(read(root, P02), "5.") or []
    not_est = len(re.findall(r"^\d+\. \*\*", "\n".join(sec5), re.MULTILINE))
    if not_est != 3:
        findings.append("papers/02 §5 carries %d not-established rows, expected 3" % not_est)
    sec5_text = "\n".join(sec5)
    unresolved = [pid for pid, row in rows if len(row) > 2 and "not resolved" in row[2]]
    for pid, row in rows:
        if pid not in unresolved:
            continue
        # §5 records the two attribution-only rows by their author and year rather than by id, so the row is
        # established by either name. An unresolved row named in neither form is a row nobody accounted for.
        surname = re.match(r"[A-Z][A-Za-z-]+", row[1])
        if pid not in sec5_text and (surname is None or surname.group(0) not in sec5_text):
            findings.append("%s is unresolved and §5 names neither its id nor its author" % pid)
    failed = re.findall(r"`(10\.[^`]+)` \| (404|resolves, to a different paper)", read(root, P02))
    if len(failed) < 5:
        findings.append("papers/02 §6 records %d failed draft handles; the search produced five"
                        % len(failed))
    stmt = norm("".join(section(read(root, P02), "2.") or []))
    for needle in ("Mandelstam", "Margolus", "Bekenstein", "Schumacher", "Lloyd", "Jordan", "Lee"):
        if needle not in stmt:
            findings.append("papers/02 §2 no longer carries the %s row" % needle)
    return findings, []


def cell_boundary(root, ctx):
    findings = []
    for doc in SCANNED:
        text = read(root, doc)
        for i, line in enumerate(text.split("\n"), 1):
            for name, pat in PRIVACY_PATTERNS:
                if pat.search(line):
                    findings.append("%s:%d %s pattern: %s" % (doc, i, name, line.strip()[:70]))
            for name, pat in OFFERING_PATTERNS:
                if pat.search(MATH_PAIR_RE.sub("", line)):
                    findings.append("%s:%d %s pattern: %s" % (doc, i, name, line.strip()[:70]))
            if SCRATCH_RE.search(line):
                findings.append("%s:%d points a reader at unpublished scratch: %s"
                                % (doc, i, SCRATCH_RE.search(line).group(0)))
            if MARKER_RE.search(line):
                findings.append("%s:%d carries a draft marker" % (doc, i))
            for w in BANNED_CASE_SENSITIVE:
                if re.search(r"\b%s\b" % re.escape(w), line):
                    findings.append("%s:%d uses the figurative word %r: %s"
                                    % (doc, i, w, line.strip()[:60]))
            for p in BANNED_PHRASES:
                if p in line:
                    findings.append("%s:%d uses the figurative phrase %r: %s"
                                    % (doc, i, p, line.strip()[:60]))
    if len(read(root, "README.md").split("\n")) > 400:
        findings.append("README.md exceeds 400 lines; the estate's record lanes stay under that")
    return findings, []


def fetch(url, timeout=NET_TIMEOUT):
    req = urllib.request.Request(url, headers={"User-Agent": "check_speed/1.0 (record verification)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as fh:
            return fh.status, len(fh.read())
    except urllib.error.HTTPError as exc:
        return exc.code, 0
    except Exception:  # noqa: BLE001 — a route that will not answer is a row, not a crash
        return None, 0


def cell_net(root, ctx):
    if not ctx.get("net"):
        return [], [("NET", "offline: pass --net to re-resolve the DOIs and the pinned blob routes")]
    findings = []
    p02 = read(root, P02)
    handles = sorted(doi_handles(p02) - {"10.5281/zenodo.18407686"})
    ok = 0
    for doi in handles:
        status, _n = fetch("https://doi.org/api/handles/" + doi)
        if status == 200:
            ok += 1
        else:
            findings.append("DOI %s reads %s through the handle API" % (doi, status))
    routes = all_blob_routes(root)
    live = 0
    for repo, sha, path in routes:
        status, _n = fetch("https://github.com/aevov/%s/blob/%s/%s" % (repo, sha, path))
        if status == 200:
            live += 1
        else:
            findings.append("blob route %s/%s reads %s" % (repo, path, status))
    print("net: %d of %d DOIs resolve, %d of %d blob routes answer" % (ok, len(handles), live, len(routes)))
    return findings, []


# ---------------------------------------------------------------- runner

def run(root, ctx):
    _CTX["ctx"] = ctx
    findings, skips = [], []
    for name, fn in (("FILES", lambda: cell_files(root)),
                     ("ROWS", lambda: cell_rows(root)),
                     ("LABELS", lambda: cell_labels(root)),
                     ("UNEARNED", lambda: cell_unearned(root, ctx)),
                     ("PROVENANCE", lambda: cell_provenance(root, ctx)),
                     ("CENSUS", lambda: cell_census(root, ctx)),
                     ("ANCHORS", lambda: cell_anchors(root, ctx)),
                     ("PINS", lambda: cell_pins(root, ctx)),
                     ("DATES", lambda: cell_dates(root)),
                     ("CITATION", lambda: cell_citation(root)),
                     ("LICENSE", lambda: cell_license(root)),
                     ("PRIOR", lambda: cell_prior(root)),
                     ("BOUNDARY", lambda: cell_boundary(root, ctx)),
                     ("NET", lambda: cell_net(root, ctx))):
        out = fn()
        if isinstance(out, tuple):
            found, skipped = out
        else:
            found, skipped = out, []
        findings += ["%s: %s" % (name, f) for f in found]
        skips += list(skipped)
    return findings, skips


def manifest(root):
    for rel in listed_files(root):
        path = os.path.join(root, rel)
        print("%-46s %8d  %s" % (rel, os.path.getsize(path), sha256_file(path)))
    print("scanned: %s" % ", ".join(SCANNED))
    print("excluded from BOUNDARY: %s (it carries the patterns as literals)" % CHECKER)
    print("excluded from the tree (dated raw reads, not published): work/")


# ---------------------------------------------------------------- mutation helpers

def sub_once(text, old, new, cell):
    if text.count(old) != 1:
        raise SystemExit("%s: anchor %r appears %d times, not 1" % (cell, old[:48], text.count(old)))
    return text.replace(old, new)


def delete_line(text, needle, cell):
    lines = text.split("\n")
    out = [l for l in lines if needle not in l]
    if len(out) == len(lines):
        raise SystemExit("%s: no line matched %r" % (cell, needle))
    return "\n".join(out)


def bump_census(root, filename):
    """Change one published lane count so the CENSUS re-run disagrees with that row."""
    text = read(root, filename)
    m = re.search(r"^\| `auf` \| (\d+) \|", text, re.MULTILINE)
    if not m:
        raise SystemExit("CENSUS: papers/01 §2's auf row is not where the cell reads it")
    return text[:m.start(1)] + str(int(m.group(1)) + 1) + text[m.end(1):]


def bump_census_total(root, filename):
    """Change the published Total row only, so the per-lane rows still read back and the totals check is the
    one that disagrees."""
    text = read(root, filename)
    m = re.search(r"^\| \*\*Total\*\* \| \*\*(\d+)\*\* \|", text, re.MULTILINE)
    if not m:
        raise SystemExit("CENSUS: papers/01 §2's Total row is not where the cell reads it")
    return text[:m.start(1)] + str(int(m.group(1)) + 1) + text[m.end(1):]


def corrupt_pin(root):
    """Corrupt the digest in the first README §11 pin row. The row is read from the table rather than typed,
    so the mutant still builds when a pin moves."""
    text = read(root, "README.md")
    m = re.search(r"\| `([0-9a-f]{40})` \|\n", text)
    if not m:
        raise SystemExit("PINS: no README §11 pin row carries a 40-hex digest")
    bad = m.group(1)[:-1] + ("0" if m.group(1)[-1] != "0" else "1")
    return text[:m.start(1)] + bad + text[m.end(1):]


def wrong_figure_line(root):
    text = read(root, P01)
    if "`auf/AFOLABI_RESONANCE_SCALE.md:66`" not in text:
        raise SystemExit("ANCHORS: papers/01 §3 no longer cites F-8 at AFOLABI_RESONANCE_SCALE.md:66")
    return text.replace("`auf/AFOLABI_RESONANCE_SCALE.md:66`", "`auf/AFOLABI_RESONANCE_SCALE.md:400`", 1)


def broken_quote(root):
    text = read(root, P01)
    if '"3x faster progress"' not in text:
        raise SystemExit("ANCHORS: papers/01 §3 no longer prints F-4's verbatim figure")
    return text.replace('"3x faster progress"', '"2x slower progress"', 1)


def bad_printed_line(root):
    """Move one line number in papers/01 §4's quoted block. The block is read only by PROVENANCE, so the
    mutation breaks the read-back check and nothing else."""
    text = read(root, P01)
    needle = ":29  self.optimized_latency_ms *= 0.3"
    if text.count(needle) != 1:
        raise SystemExit("PROVENANCE: papers/01 §4 no longer prints the second multiplier at :29")
    return text.replace(needle, ":30  self.optimized_latency_ms *= 0.3", 1)


def drop_propagation_site(root):
    """Drop one row from papers/01 §4's site table, leaving the other eight anchored where the cell reads them.
    The count check is the one that disagrees, not the read-back of a moved line."""
    text = read(root, P01)
    needle = "| `auf/lib/aevov/biology.auf:15` |"
    if text.count(needle) != 1:
        raise SystemExit("PROVENANCE: papers/01 §4 no longer tabulates the biology.auf site")
    line = [l for l in text.split("\n") if l.startswith(needle)][0]
    return text.replace(line + "\n", "", 1)


def unanchor_status_row(root):
    """Blank a graded row's Anchor column, so the status reads high with nothing under it. The row is found by
    its name and its date column rather than by its figures, so the counts in it may move."""
    text = read(root, "STATUS.md")
    m = re.search(r"^\| Vocabulary \|.*?\| graded \| \d{4}-\d\d-\d\d \|", text, re.MULTILINE)
    if not m:
        raise SystemExit("UNEARNED: STATUS.md no longer carries a graded Vocabulary row with a date column")
    return text[:m.end()] + " read on the date claimed |" + text[m.end():]


MUTANTS = (
    ("FILES", "README.md",
     lambda t, r: delete_line(t, "| `LICENSE` |", "FILES"),
     "not in README §11's inventory"),
    ("ROWS", "CONDITIONS.md",
     lambda t, r: sub_once(t, "Falsifier. Two readings", "Two readings", "ROWS"),
     "is missing its Falsifier block"),
    ("LABELS", "CONDITIONS.md",
     lambda t, r: sub_once(t, "Status. `hypothesis`, and the label is the estate's own posture",
                           "Status. `established`, and the label is the estate's own posture", "LABELS"),
     "is not one of the estate's four"),
    ("UNEARNED", "STATUS.md",
     lambda t, r: unanchor_status_row(r),
     "reads graded with no file, section, count or gate anchor"),
    ("UNEARNED", "README.md",
     lambda t, r: sub_once(t, "## 1. The name and what it designates",
                           "## 1. The name and what it designates\n\n"
                           "The twenty-level carrier is faster than a binary carrier.",
                           "UNEARNED"),
     "with no refusal word in the sentence"),
    ("PROVENANCE", P01,
     lambda t, r: bad_printed_line(r),
     "papers/01 §4 prints"),
    ("PROVENANCE", P01,
     lambda t, r: drop_propagation_site(r),
     "papers/01 §4 tabulates"),
    ("CENSUS", P01,
     lambda t, r: bump_census(r, P01),
     "the table says"),
    ("CENSUS", P01,
     lambda t, r: bump_census_total(r, P01),
     "re-run totals A/B/C ="),
    ("ANCHORS", P01,
     lambda t, r: wrong_figure_line(r),
     "cites an empty or absent line"),
    ("ANCHORS", P01,
     lambda t, r: broken_quote(r),
     "prints"),
    ("PINS", "README.md",
     lambda t, r: corrupt_pin(r),
     "does not hold",
     # A pin is the substrate, not a sentence: corrupting one moves every cell that resolves an anchor through
     # it. Those three findings are the expected consequence, so the row names them and a fourth is a leak.
     ("PROVENANCE", "CENSUS", "ANCHORS")),
    ("DATES", "README.md",
     lambda t, r: sub_once(t, "| 2026-02-06T11:59:09-08:00 |", "| 2026-11-06T11:59:09-08:00 |", "DATES"),
     "not in date order"),
    ("CITATION", "CITATION.bib",
     lambda t, r: sub_once(t, "  doi           = {10.1038/35023282},", "  doi           = {10.1038/3502328X},",
                           "CITATION"),
     "papers/02 never prints"),
    ("LICENSE", "LICENSE",
     lambda t, r: sub_once(t, "The designation\nis licensable; no speed advantage is claimed by it.",
                           "The designation is licensable and this lane states its speed advantage.",
                           "LICENSE"),
     "does not carry the sentence README §10 names"),
    ("PRIOR", P02,
     lambda t, r: sub_once(t, "| P-7 | Schumacher and Westmoreland, 1997",
                           "| P-7b | Schumacher and Westmoreland, 1997", "PRIOR"),
     "expected a gap-free P-1"),
    ("BOUNDARY", "README.md",
     lambda t, r: sub_once(t, "## 1. The name and what it designates",
                           "## 1. The name and what it designates\n\n"
                           "TODO: carry the delineation sentence here.",
                           "BOUNDARY"),
     "carries a draft marker"),
)


# ---------------------------------------------------------------- selftest

def selftest(root):
    tmp = tempfile.mkdtemp(prefix="speed-selftest-")
    failures = 0
    try:
        for name in FILES:
            dst = os.path.join(tmp, name)
            os.makedirs(os.path.dirname(dst) or tmp, exist_ok=True)
            shutil.copy2(os.path.join(root, name), dst)
        base_findings, base_skips = run(tmp, {})
        print("baseline: %d findings, %d skips" % (len(base_findings), len(base_skips)))
        for f in base_findings:
            print("  BASELINE FINDING %s" % f)
        if base_findings:
            failures += 1
        for s in base_skips:
            print("  BASELINE SKIP %s — %s" % s)
        covered = {entry[0] for entry in MUTANTS}
        uncovered = [c for c in OFFLINE if c not in covered]
        if uncovered:
            failures += 1
            print("  NO MUTANT for: %s" % ", ".join(uncovered))
        for entry in MUTANTS:
            cell, filename, transform, expected = entry[:4]
            collateral = entry[4] if len(entry) > 4 else ()
            work = tempfile.mkdtemp(prefix="mutant-", dir=tmp)
            for name in FILES:
                dst = os.path.join(work, name)
                os.makedirs(os.path.dirname(dst) or work, exist_ok=True)
                shutil.copy2(os.path.join(root, name), dst)
            path = os.path.join(work, filename)
            with open(path, encoding="utf-8") as fh:
                original = fh.read()
            try:
                mutated = transform(original, work)
            except SystemExit as exc:
                print("MUTANT %-11s %-30s UNBUILDABLE: %s" % (cell, filename, exc))
                failures += 1
                continue
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(mutated)
            findings, _ = run(work, {})
            hit = [f for f in findings if f.startswith(cell + ":") and expected in f]
            leak = [f for f in findings
                    if not f.startswith(cell + ":")
                    and not any(f.startswith(c + ":") for c in collateral)]
            print("MUTANT %-11s %-30s %s  findings=%d collateral=%d" % (cell, filename,
                                                                       "FIRED" if hit else "UNFIRED",
                                                                       len(findings),
                                                                       len([f for f in findings
                                                                          if any(f.startswith(c + ":")
                                                                                 for c in collateral)])))
            if not hit:
                print("  expected a %s finding containing %r" % (cell, expected))
                for f in findings:
                    print("  got %s" % f)
                failures += 1
            if leak:
                print("  LEAK into other cells: %s" % "; ".join(leak))
                failures += 1
            shutil.rmtree(work)
        print("selftest: %d mutants, %d offline cells, 1 skip named (NET), %d failures"
              % (len(MUTANTS), len(OFFLINE), failures))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 1 if failures else 0


# ---------------------------------------------------------------- main

def main(argv):
    ctx = {"estate": None, "net": False, "strict": False}
    root = HERE
    mode = "cells"
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("--estate", "--root"):
            i += 1
            if i >= len(argv):
                print("%s takes a value" % arg)
                return 2
            if arg == "--estate":
                ctx["estate"] = argv[i]
            else:
                root = argv[i]
        elif arg == "--net":
            ctx["net"] = True
        elif arg == "--strict":
            ctx["strict"] = True
        elif arg == "--manifest":
            mode = "manifest"
        elif arg == "--selftest":
            mode = "selftest"
        elif arg in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            print("unknown argument %s" % arg)
            return 2
        i += 1

    if mode == "manifest":
        manifest(root)
        return 0
    if mode == "selftest":
        return selftest(root)

    findings, skips = run(root, ctx)
    for s in skips:
        print("SKIP %s — %s" % s)
    for f in findings:
        print("FINDING %s" % f)
    print("%d cells, %d findings, %d skips, strict=%s"
          % (len(CELLS), len(findings), len(skips), ctx["strict"]))
    if findings:
        print("FAIL")
        return 1
    if skips and ctx["strict"]:
        print("FAIL (strict: %d named skips)" % len(skips))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
