#!/usr/bin/env python3
"""Checks for a case-reenactment fact sheet and outline.

  check_sheet.py sources fact-sheet.md
      every numbered fact names a document and a page, photo or box
  check_sheet.py scrub fact-sheet-clean.md [--deny deny.txt] [more files...]
      no term from deny.txt, no health word, nothing shaped like a case,
      report, citation, plate, VIN, phone or birth-date number
  check_sheet.py trace outline.md fact-sheet-clean.md
      every [F12] tag points to a fact that exists; every Narration: or
      On screen: line carries an [F..] tag or [drawn]

Prints findings and exits 1 if there are any. Reads only; writes nothing.
"""
import re
import sys
from pathlib import Path

FACT = re.compile(r"^\s*(\d+)\.\s")
SOURCE = re.compile(
    r"(\bpp?\.\s*\d|\bpages?\s+\d|\bphotos?\s*#?\d|\bbox\b|\bdiagram\b|\bnarrative\b|\bline\s+\d|\bexhibit\s+\w)",
    re.I,
)
HEALTH = [
    "injur", "illness", "diabet", "seizure", "stroke", "heart attack", "episode",
    "medical", "medicat", "hospital", "ambulance", "paramedic", "emt\\b", "treatment",
    "diagnos", "surgery", "fracture", "concussion", "pain\\b", "died", "death", "deceased",
    "estate of", "autopsy", "blood alcohol", "bac\\b", "toxicolog", "intoxicat",
    "pregnan", "disabilit", "therapy", "chiropract", "discharge",
]
NUMBERS = {
    "case/report/citation-like number": r"\b\d{2,4}-\d{3,}(?:-[A-Z0-9]+)?\b",
    "long id number": r"\b\d{7,}\b",
    "VIN-like": r"\b[A-HJ-NPR-Z0-9]{17}\b",
    "phone-like": r"\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b",
    "full date": r"\b\d{1,2}/\d{1,2}/\d{2,4}\b",
    "street address": r"\b\d{2,6}\s+[NSEW]?\.?\s*[A-Z][a-z]+\s+(St|Street|Ave|Avenue|Rd|Road|Blvd|Dr|Drive|Ln|Lane|Hwy)\b",
}


def facts(text):
    """Return {number: full text} for numbered facts, joining wrapped lines."""
    out, cur = {}, None
    for line in text.splitlines():
        m = FACT.match(line)
        if m:
            cur = int(m.group(1))
            out[cur] = line
        elif cur is not None and line.startswith(("   ", "\t")) and line.strip():
            out[cur] += " " + line.strip()
        elif not line.strip() or line.startswith("#"):
            cur = None
    return out


def sources(path):
    fs = facts(Path(path).read_text())
    bad = [f"fact {n}: no document and page: {t.strip()[:110]}" for n, t in fs.items() if not SOURCE.search(t)]
    print(f"{len(fs)} facts, {len(bad)} without a page source")
    return bad


def scrub(paths, deny):
    terms = []
    if deny:
        terms = [t.strip() for t in Path(deny).read_text().splitlines() if t.strip() and not t.startswith("#")]
    found = []
    for p in paths:
        for i, line in enumerate(Path(p).read_text().splitlines(), 1):
            low = line.lower()
            for t in terms:
                if t.lower() in low:
                    found.append(f"{p}:{i}: a deny-list term (line not shown, so the term is not printed)")
                    break
            for h in HEALTH:
                if re.search(r"\b" + h, low):
                    found.append(f"{p}:{i}: health word '{h.strip(chr(92) + 'b')}': {line.strip()[:110]}")
            for label, rx in NUMBERS.items():
                if re.search(rx, line):
                    found.append(f"{p}:{i}: {label}: {line.strip()[:110]}")
    print(f"{len(paths)} file(s), {len(terms)} deny terms, {len(found)} hits")
    return found


def trace(outline, sheet):
    known = set(facts(Path(sheet).read_text()))
    bad = []
    for i, line in enumerate(Path(outline).read_text().splitlines(), 1):
        for tag in re.findall(r"\[F([\d,\s F]+)\]", line):
            for n in re.findall(r"\d+", tag):
                if int(n) not in known:
                    bad.append(f"{outline}:{i}: [F{n}] is not a fact in the sheet")
        if re.search(r"(Narration|On screen)\s*:", line, re.I) and not re.search(r"\[(F\d|drawn)", line, re.I):
            bad.append(f"{outline}:{i}: no [F..] or [drawn] tag: {line.strip()[:110]}")
    print(f"{len(known)} facts in the sheet, {len(bad)} trace problems")
    return bad


def main(argv):
    if len(argv) < 3 or argv[1] not in ("sources", "scrub", "trace"):
        print(__doc__)
        return 2
    mode, rest = argv[1], argv[2:]
    if mode == "sources":
        out = sources(rest[0])
    elif mode == "scrub":
        deny = None
        if "--deny" in rest:
            k = rest.index("--deny")
            deny = rest[k + 1]
            rest = rest[:k] + rest[k + 2:]
        out = scrub(rest, deny)
    else:
        out = trace(rest[0], rest[1])
    for line in out:
        print(line)
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
