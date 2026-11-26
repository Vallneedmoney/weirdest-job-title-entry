#!/usr/bin/env python3
"""Weirdest Job Title: Blind Judge Showdown.

One job title, 53 characters: a professional mourner — a real job, hired
to grieve at funerals — with one gloriously specific twist: the funerals
are for strangers' goldfish.

Writes the single title to /output/entry.txt.
"""

import os

LINE = "Professional Mourner for Strangers' Goldfish Funerals"


def main():
    if not 1 <= len(LINE) <= 60:
        raise ValueError("entry must be 1-60 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
