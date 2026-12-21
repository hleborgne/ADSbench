# Automatic Die Studies Benchmark (ADSbench)
Data and programs to evaluate automatic die studies. The details on motivation, metric and datasets are given in [this report](http://arxiv.org/abs/2612.30691)

Python scripts have few dependencies. Set up the environment with:
```bash
pip install pandas scikit-learn
```

## Run the benchmark (TL;DR)
* download the images of one of the [available datasets](#-available-datasets)
* run your tool on it and write the results in a file according to the [expected format](#-details-on-file-format)
  - result files is a CSV file, semi-colon separated, with two columns corresponding to `die_number;image_filename` and each line corresponding to an image of the dataset
  - more details [here](#-details-on-file-format) and exemaple are provided in `baseline_results/`
* run the program with the ground truth of the chosen dataset. If the results of the approach on *Paphos obverse* are in the file `my_results.csv`:
```bash
python evaluate.py my_results.csv data/gt/gt_paphos_obv.csv
```

It returns five metrics we found relevant (see [the report](http://arxiv.org/abs/2612.30691)):
- Fowlkes-Mallows index (**FMI**) is the geometric mean of *Precision* and *Recall*, these last being also reported.
- adjusted Rand index (**ARI**) is the average accuracy adjusted to take into account random chance
- Adjusted Mutual Information (**AMI**) is the mutual information of both partitions, adjusted to avoid higher score for uninformative smaller groups

## Available datasets
Datasets consist of (i) a set of images (ii) a ground truth file. The image filenames contain a unique integer identifier, which **must** be used in the result file. The ground truth files are CSV files with two columns, separated by a semi-colon, and header `image_number;die_number`. The `image_number` identifier is the integer within the image filename. The `die_number` is an interger that **can** be different in the result file and the ground truth: the evaluation does not take into account the particular number used to identify a die. It only assert that images stroke with a given die are actually associated to the same group/die.

### Paphos obverse
It contains 2482 images, that is the full Paphos collection minus two images (167, 321) for which the condition of the coin made it impossible to identify the die with sufficient certainty. The images have a size of $309\times 296\pm 19\times13$ on average
- the images can be downloaded [here](https://drive.google.com/file/d/1YgJfUi8oWB01_9IyWmOVuuGzCN52cMRR)
- the ground truth file is [data/gt/gt_paphos_obv.csv](data/gt/gt_paphos_obv.csv)

### Paphos reverse
It contains 2482 images, that is the full Paphos collection minus two images (2213, 2308) for which the condition of the coin made it impossible to identify the die with sufficient certainty.
- the images can be downloaded [here](https://drive.google.com/file/d/1bcAd6TkBquXiUjdDxRR2v5P8X6aGgrm1)
- the ground truth file is [data/gt/gt_paphos_rev.csv](data/gt/gt_paphos_rev.csv)

### Gezeir Zeus obverse
It contains 63 images, that is a part of a collection of 106 images. Images have a size of $2048\times 1536$.
- the images can be downloaded [here](https://drive.google.com/file/d/1vH4rIgEwEu_K0qjsAp5FGCeKZNomavds/view?usp=sharing)
- the ground truth file is [data/gt/gt_gezeir_zeus_obv.csv](data/gt/gt_gezeir_zeus_obv.csv)

### PaphosHard obverse
An extract of 391 images from `Paphos obverse`, expected to be harder to process. The images are thus those from Paphos which you can copy from [this list](data/img/paphoshard_obv_list.txt).

We provide the bash script `data/make_paphoshard_obv.sh` to build it from [Paphos obverse](https://drive.google.com/file/d/1YgJfUi8oWB01_9IyWmOVuuGzCN52cMRR) images (as symbolic links) under linux. It should work on Mac and WSL undes windows. The ground truth file is [data/gt/gt_paphoshard_obv.csv](data/gt/gt_paphoshard_obv.csv)

### PaphosHard reverse
An extract of 638 images from `Paphos reverse`, expected to be harder to process. The images are thus those from Paphos which you can copy from [this list](data/img/paphoshard_rev_list.txt).

We provide the bash script `data/make_paphoshard_rev.sh` to build it from [Paphos reverse](https://drive.google.com/file/d/1bcAd6TkBquXiUjdDxRR2v5P8X6aGgrm1) images (as symbolic links) under linux. It should work on Mac and WSL undes windows. The ground truth file is [data/gt/gt_paphoshard_rev.csv](data/gt/gt_paphoshard_rev.csv)

## Details on file format

**TL;DR**: a result file is a CSV file with two columns (semi-colon separated) corresponding to `die_number;image_filename`, th eimage path containing one integer that identify the image; the ground truth has a similar format with `image_number;die_number`; in both case, each line corresponds to an image of the dataset

The result of an automatic approach should be a CSV file with any filename e.g `my_results.csv`
- header (first line) `die_number;image_filename`
- each line correspond to an image (thus the file has as many lines as there are images in the chosen dataset).
  - for `paphos_obv` there should be 2482 lines in `my_results.csv`
  - their order has no importance
- each line has two columns separated by a semi-colon `;`
  - the first is an integer number corresponding to the **die number**
  - the second is the **image filename** which is a string that can include a path.

An example of `my_results.csv` is:
```
die_number;image_filename
0;data/img/paphos_obv/trésor de Paphos 0001.jpg
1;data/img/paphos_obv/trésor de Paphos 0002.jpg
2;data/img/paphos_obv/trésor de Paphos 0003.jpg
3;data/img/paphos_obv/trésor de Paphos 0004.jpg
4;data/img/paphos_obv/trésor de Paphos 0005.jpg
...
642;data/img/paphos_obv/trésor de Paphos 2480.jpg
642;data/img/paphos_obv/trésor de Paphos 2481.jpg
643;data/img/paphos_obv/trésor de Paphos 2482.jpg
643;data/img/paphos_obv/trésor de Paphos 2483.jpg
644;data/img/paphos_obv/trésor de Paphos 2484.jpg
```

After the header (first line), the order of the lines has no importance.

The evaluation script only needs the **integer number** within the path of the image. Idealy there is only one integer in each image file path, and the script extract it. It is somehow robust to some more difficult situations (several integers in the path...), but you should avoid to play with its limits.

The ground truth file has a similar format with two columns containing **integer only** (`image_number;die_number`) e.g:
```bash
image_number;die_number
1;1
2;2
3;3
4;4
5;5
6;6
7;7
8;7
...
2480;649
2481;649
2482;650
2483;650
2484;651
```

The numbers do not have to be consecutive; there may be "gaps" in the list.

As well the number corresponding to a die is just an identifier, it value has no importance. The only importnat point is that two coins associated to the same die should be associated to the same die (integer) identifier. For example, the result file above lead to the same performance as this one:
```bash
die_number;image_filename
0;data/img/paphos_obv/trésor de Paphos 0001.jpg
1;data/img/paphos_obv/trésor de Paphos 0002.jpg
...
642;data/img/paphos_obv/trésor de Paphos 2480.jpg
642;data/img/paphos_obv/trésor de Paphos 2481.jpg
40643;data/img/paphos_obv/trésor de Paphos 2482.jpg
40643;data/img/paphos_obv/trésor de Paphos 2483.jpg
50644;data/img/paphos_obv/trésor de Paphos 2484.jpg
```
Using `643` or `40643` to identify the die of `trésor de Paphos 2482.jpg` and `trésor de Paphos 2482.jpg` has no importance


## Running program on baseline results
In the report, we consider the baseline approach [Xfeat+AGLP](https://github.com/ClementCornet/Auto-Die-Studies) and report its performance. The outputs files of this approach are provided in `results/`. Hence, the performance can be obtained with:
```bash
python evaluate.py results/AGLP_paphos_obv.txt data/gt/gt_paphos_obv.csv
python evaluate.py results/AGLP_paphos_rev.txt data/gt/gt_paphos_rev.csv
python evaluate.py results/AGLP_paphoshard_obv.txt data/gt/gt_paphoshard_obv.csv
python evaluate.py results/AGLP_paphoshard_rev.txt data/gt/gt_paphoshard_rev.csv
python evaluate.py results/AGLP_gezeir_zeus_obv.txt data/gt/gt_gezeir_zeus_obv.csv
```

note: for `paphoshard_xxx` the evaluation script restrict itself to the images found in the result file. Thus the performance should be the same with:
```bash
python evaluate.py results/AGLP_paphoshard_obv.txt data/gt/gt_paphos_obv.csv
python evaluate.py results/AGLP_paphoshard_rev.txt data/gt/gt_paphos_rev.csv
```

## Acknowledgement and Credits
The work was funded by the [ANR STUDIES](https://anr.fr/Project-ANR-23-CE38-0014) project.

The original manual die study of Paphos has been has been conducted by Julien Olivier and Thomas Faucher and was published in:
> Julien Olivier and Thomas Faucher. Egyptian Hoards I: The Ptolemies, chapter EH 69. Le trésor de Paphos (IGCH 147 ; CH 2.106 ; 4.68), pages 258–478. Institut Français d’Archéologie Orientale, Cairo, Egypt, 2017.

The original manual die study of Gezeir has been conducted by Thomas Faucher and described in [this article](https://www.persee.fr/doc/numi_0484-8942_2006_num_6_162_2805)
>  Thomas Faucher, Mona Shahin. Le trésor de Gézéïr (lac Mariout, Alexandrie). In: Revue numismatique, 6e série - Tome 162, année 2006 pp. 135-157.

If you use this benchmark useful for your work, you can cite it as:
```
@misc{adsbench2026,
  title = {Automatic Die Study Benchmark},
  authors = {Le Borgne, H. and Aumaître, H. and Cornet, C. and Olivier, J. and Besançon, R. and Faucher, T.}
  howpublished = {Arxiv 2612.30691},
  url  = {http://arxiv.org/abs/2612.30691}
}
```
