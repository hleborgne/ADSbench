# program to evaluate performance from an automatic die study with a manual ground truth
# USAGE:
#         python die_study.txt gt.txt

import pandas as pd
import sys
from pathlib import Path
from evaluation import guess_from_path_and_evaluate

HELP=f'USAGE: python {sys.argv[0]} die_study.txt gt.txt\n \
\n \
The files must be text files formated as below. \n \
    The *image_filename* of die_study.txt must \n \
    contain *one integer number* and, idealy, only one \n \
    corresponding to the image_number used in the ground truth \n \
\n \
die_study.txt format [die_number;image_filename]\n \
        0;path/to/image_0001.jpg \n \
        1;path/to/image_0002.jpg \n \
        2;path/to/image_0003.png \n \
        3;path/to/image_0004.jpg \n \
        4;path/to/image_0005.jpg \n \
          (...) \n \
        641;path/to/image_2481.jpg \n \
        642;path/to/image_2482.JPG \n \
        642;path/to/image_2483.jpg \n \
        643;path/to/image_2484.jpg \n \
gt.txt format [image_number; die_number] \n \
        1;1 \n \
        2;2 \n \
        3;2 \n \
        4;3 \n \
          (...) \n \
        2482;650 \n \
        2483;650 \n \
        2484;651\n'

if len(sys.argv) != 3:
    print(HELP)
    sys.exit(0)

if not Path(sys.argv[1]).is_file():
    print(f'!!! can\'t find result file {sys.argv[1]}')
    sys.exit(0)
    
if not Path(sys.argv[2]).is_file():
    print(f'!!! can\'t find ground truth file {sys.argv[2]}')
    sys.exit(0)
    

die_study = pd.read_csv(sys.argv[1],sep=';',names=['die','image_filename'], dtype={'die':int, 'image_filename':str}, header=None)
guess_from_path_and_evaluate(die_study['image_filename'].to_list(), die_study['die'].to_list(), sys.argv[2])
