#!/usr/bin/env python3
"""Weirdest Job Title — an entry for make.fun's blind judge showdown.

The joke is a job title that sounds almost plausible until the very last
word: somebody is paid to mourn, professionally, at funerals held for the
goldfish of complete strangers. The humour lives entirely inside the
title itself — one line, 53 characters, no setup and no punchline beyond
the job description.

Running this script checks the title against the 60-character limit and
writes it to /output/entry.txt.
"""

import os

LINE = "Professional Mourner for Strangers' Goldfish Funerals"


def main():
    if not 1 <= len(LINE) <= 60:
        raise ValueError("entry must be 1-60 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
