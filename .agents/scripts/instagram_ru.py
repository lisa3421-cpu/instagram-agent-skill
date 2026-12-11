#!/usr/bin/env python3
"""Russian Unicode compatibility layer; leaves upstream scripts unchanged."""
import argparse
import importlib.util
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
WORD_RE = re.compile(r"[A-Za-zА-Яа-яЁё0-9$₽%'’]+(?:-[A-Za-zА-Яа-яЁё0-9]+)*")
HASHTAG_RE = re.compile(r"(?:^|\s)(#[\w]+)", re.UNICODE)
CONCRETE_RE = re.compile(r"[\$₽]\s?\d|\b\d[\d,.]*\b|(?<!^)\b[A-ZА-ЯЁ][a-zа-яё]{2,}\b", re.MULTILINE)

def load(name):
    folder = {"beats": "ig-reel", "caption": "ig-caption"}[name]
    spec = importlib.util.spec_from_file_location("instagram_upstream_" + name, ROOT / "skills" / folder / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.CONCRETE_RE = CONCRETE_RE
    if name == "beats":
        module.WORD_RE = WORD_RE
    else:
        module.HASHTAG_RE = HASHTAG_RE
    return module

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", choices=("beats", "caption"))
    args, rest = parser.parse_known_args()
    module = load(args.tool)
    sys.argv = [args.tool + ".py", *rest]
    module.main()

if __name__ == "__main__":
    main()
