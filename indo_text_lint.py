#!/usr/bin/env python3
"""Lint stiff, literal-translation Indonesian in AI-generated text.

Indonesian output from LLMs often reads like word-for-word English:
"melakukan pengelolaan terhadap data" instead of "mengelola data".
This linter flags those patterns and suggests the natural phrasing.

Usage:
    python3 indo_text_lint.py artikel.txt
    cat artikel.txt | python3 indo_text_lint.py --json
"""
import argparse
import json
import re
import sys

# (pattern, suggestion, why)
RULES = [
    (r"\bmelakukan\s+(\w+an)\s+terhadap\b", r"gunakan kata kerja langsung",
     "terjemahan literal 'perform ... of'"),
    (r"\badalah\s+merupakan\b", "pilih salah satu: adalah / merupakan",
     "dua kopula bertumpuk"),
    (r"\bdikarenakan\b", "karena", "bentuk tidak baku"),
    (r"\bagar\s+supaya\b", "agar / supaya", "sinonim bertumpuk"),
    (r"\bdalam\s+rangka\s+untuk\b", "untuk", "bertele-tele"),
    (r"\bpada\s+saat\s+ini\b", "saat ini / sekarang", "bertele-tele"),
    (r"\bdi\s+mana\b(?=\s+\w+\s+(?:adalah|merupakan))", "yang / tempat",
     "'di mana' bukan kata hubung penjelas"),
    (r"\byang\s+mana\b", "yang", "terjemahan literal 'which'"),
    (r"\bhal\s+ini\s+dikarenakan\b", "ini karena", "bertele-tele"),
    (r"\bsangatlah\b", "sangat", "akhiran -lah berlebihan"),
    (r"\bpara\s+hadirin\s+sekalian\b", "hadirin", "'para' dan 'sekalian' ganda"),
    (r"\bdemi\s+untuk\b", "demi / untuk", "sinonim bertumpuk"),
    (r"\bsejak\s+dari\b", "sejak", "'dari' berlebih"),
    (r"\bturun\s+ke\s+bawah\b", "turun", "pleonasme"),
    (r"\bnaik\s+ke\s+atas\b", "naik", "pleonasme"),
    (r"\bmaju\s+ke\s+depan\b", "maju", "pleonasme"),
    (r"\bkembali\s+lagi\b", "kembali / lagi", "pleonasme"),
    (r"\bberbagai\s+macam\b", "berbagai / bermacam-macam", "pleonasme"),
    (r"\bmemungkinkan\s+\w+\s+untuk\s+melakukan\b",
     "membantu ... (kata kerja langsung)", "terjemahan literal 'allows ... to perform'"),
    (r"\bmerupakan\s+salah\s+satu\s+dari\b", "termasuk / salah satu",
     "terjemahan literal 'is one of the'"),
    (r"\bdi\s+dalam\s+hal\s+ini\b", "dalam hal ini", "bertele-tele"),
    (r"\bterima\s+kasih\s+banyak\s+atas\s+perhatiannya\b",
     "terima kasih atas perhatiannya", "klise penutup"),
]
COMPILED = [(re.compile(p, re.IGNORECASE), s, w) for p, s, w in RULES]


def lint(text):
    findings = []
    for pattern, suggestion, why in COMPILED:
        for m in pattern.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            findings.append({"line": line, "match": m.group(0),
                             "suggestion": suggestion, "why": why})
    return sorted(findings, key=lambda f: f["line"])


def score(text, findings):
    words = max(len(text.split()), 1)
    return max(0, round(100 - len(findings) / words * 1000))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", nargs="?", help="text file (default: stdin)")
    ap.add_argument("--json", action="store_true", help="JSON output")
    args = ap.parse_args(argv)
    text = (open(args.file, encoding="utf-8").read()
            if args.file else sys.stdin.read())
    findings = lint(text)
    result = {"score": score(text, findings), "findings": findings}
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for f in findings:
            print(f"baris {f['line']}: \"{f['match']}\" -> {f['suggestion']} "
                  f"({f['why']})")
        print(f"\nSkor keluwesan: {result['score']}/100 "
              f"({len(findings)} temuan)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
