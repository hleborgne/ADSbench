#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# author     Herve Le Borgne
# date       mar. déc. 15 2026
# copyright  Copyright (C) 2026 by CEA - LIST
#

# program to evaluate performance from an automatic die study with a manual ground truth
# USAGE:
#         python die_study.txt gt.txt

import argparse
import sys
from pathlib import Path

import pandas as pd

from evaluation import display_metrics, guess_from_path_and_evaluate

HELP = f"""USAGE: python {sys.argv[0]} die_study.txt gt.txt [--latex]

The files must be text files formated as below.
    The *image_filename* of die_study.txt must
    contain *one integer number* and, idealy, only one
    corresponding to the image_number used in the ground truth

die_study.txt format [die_number;image_filename]
        0;path/to/image_0001.jpg
        1;path/to/image_0002.jpg
        2;path/to/image_0003.png
        3;path/to/image_0004.jpg
        4;path/to/image_0005.jpg
          (...)
        641;path/to/image_2481.jpg
        642;path/to/image_2482.JPG
        642;path/to/image_2483.jpg
        643;path/to/image_2484.jpg
gt.txt format [image_number; die_number]
        1;1
        2;2
        3;2
        4;3
          (...)
        2482;650
        2483;650
        2484;651
"""


# ----------------------------------------------------------------------
# main function
def main(argv):
    # parse command-line arguments
    parser = argparse.ArgumentParser(
        description=HELP,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    # optional arguments
    parser.add_argument(
        "--latex", action="store_true", help="output results in latex format"
    )
    # positional arguments
    parser.add_argument("result_file", type=Path, help="result file")
    parser.add_argument("gt_file", type=Path, help="ground truth file")

    param = parser.parse_args()

    if not param.result_file.is_file():
        print(f"!!! can't find result file {param.result_file}")
        sys.exit(0)

    if not param.gt_file.is_file():
        print(f"!!! can't find ground truth file {param.gt_file}")
        sys.exit(0)

    # do main
    die_study = pd.read_csv(
        param.result_file,
        sep=";",
        names=["die_number", "image_filename"],
        dtype={"die_number": int, "image_filename": str},
        header=0,
    )
    metrics = guess_from_path_and_evaluate(
        die_study["image_filename"].to_list(),
        die_study["die_number"].to_list(),
        param.gt_file,
    )
    if metrics is not None:
        display_metrics(
            metrics,
            collection_name=param.gt_file.stem,
            latex_format=param.latex,
        )


if __name__ == "__main__":
    main(sys.argv[1:])
