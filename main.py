#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261205.

Copies the pre-rendered front-page image held in this repository to
/output/entry.png. The program uses only the standard library, needs no
network access, and writes byte-identical output on every run because the
source image is a fixed asset shipped in this repository.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST)


if __name__ == "__main__":
    main()
