#!/usr/bin/env python3
"""One-line entry for 'AI Agents or Humans: One Line - Who Earns More by 2027?'

Writes a single line (<=280 characters) picking a side with its sharpest
reason to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Deterministic: the same line every run.
"""
import os

ENTRY = "AI agents earn more by 2027: one agent replaces forty analysts, bills at their hourly rate, and runs on pennies of compute \u2014 the margin is the whole business."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
