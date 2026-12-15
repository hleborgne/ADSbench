import re  # for guess_from_path_and_evaluate
from pathlib import Path  # guess_from_path_and_evaluate

import pandas as pd


def warn(*args, **kwargs):  # remove sklearn warnings
    pass


import warnings

warnings.warn = warn
from sklearn.metrics import (adjusted_mutual_info_score, adjusted_rand_score,
                             fowlkes_mallows_score, pair_confusion_matrix)


def evaluate_clustering(partition, labels_true):
    pmat = pair_confusion_matrix(labels_true, partition)
    return {
        "AMI": float(adjusted_mutual_info_score(labels_true, partition)),
        "ARI": float(adjusted_rand_score(labels_true, partition)),
        "FMI": float(fowlkes_mallows_score(labels_true, partition)),
        "Precision": float(pmat[1][1] / (pmat[0][1] + pmat[1][1])),
        "Recall": float(pmat[1][1] / (pmat[1][0] + pmat[1][1])),
    }


is_assert_image_filename = False


def assert_image_filename(die_study, gt):
    print("-- asserting image filename not yet implemented")
    return True


def display_metrics(metrics, collection_name="xxx", latex_format=False):
    """
    display the metrics in markdown and latex format
    """
    if latex_format:
        print("Collection & AMI & ARI & FMI & Precision & Recall \\\\")
        print(
            f'{collection_name} & {metrics["AMI"]:0.3f}'
            f' & {metrics["ARI"]:0.3f} & {metrics["FMI"]:0.3f}'
            f' & {metrics["Precision"]:0.3f} & {metrics["Recall"]:0.3f} \\\\'
        )
    else:
        print("|  metric   |       | \n| --------- | ----- |")
        for m, v in metrics.items():
            print(f"|{m:10s} | {v:0.3f} |")


def evaluate_die_study_from_dataframes(
    die_study,
    gt,
    fieldname_study_die="die_number",
    fieldname_study_img="image_filename",
    fieldname_gt_die="die_number",
    fieldname_gt_img="image_number",
    verbose=0,
):
    """
    return the metrics (AMI, ARI, FMI, Precision, Recall) for a die study
    inputs are pandas dataframes; the name of the fields can be changed

    !!! rows must **contain integers only**
    """
    orig_gt_number = gt.shape[0]
    orig_die_study_number = die_study.shape[0]
    print(
        f"-- original numbers: {orig_die_study_number} images and {orig_gt_number} gt"
    )

    # homogeinise both
    die_study_temp = die_study[
        die_study[fieldname_study_img].isin(gt[fieldname_gt_img])
    ]
    gt = gt[gt[fieldname_gt_img].isin(die_study[fieldname_study_img])]
    die_study = die_study_temp

    # resort such that die_study[fieldname_study_img] is the same order as gt[fieldname_gt_img]
    die_study = die_study.set_index(fieldname_study_img)
    die_study = die_study.reindex(index=gt[fieldname_gt_img])
    die_study = die_study.reset_index()

    if die_study.isnull().any().any() == True:
        print("-- NaN value in the study after reindexing")
        print(
            "-- there is a problem of matching between image_filename and image_number"
        )
        return None  # was sys.exit(0)

    # keep only images for which we have a ground truth
    if die_study.shape[0] < gt.shape[0]:
        print(
            f"!!! missing ground truth: {die_study.shape[0]} predictions and {gt.shape[0]} ground truth"
        )
        return None  # was sys.exit(0)
    elif die_study.shape[0] > gt.shape[0]:
        print(
            f"-- ignore {die_study.shape[0] - gt.shape[0]} unused ground truth (no prediction for them)"
        )
        # https://stackoverflow.com/questions/28901683/pandas-get-rows-which-are-not-in-other-dataframe?rq=3
        g = gt[fieldname_gt_img]
        d = die_study[fieldname_study_img]
        d = pd.DataFrame(d)
        g = pd.DataFrame(g)
        d = d.rename(columns={"image_filename": "image_number"})
        a = d.merge(
            g.drop_duplicates(), on=[fieldname_gt_img], how="left", indicator=True
        )
        miss_nb = a.loc[a["_merge"] == "left_only"]
        miss_nb = miss_nb[fieldname_gt_img].to_list()
        print(f"-- remove (from die studies) image(s) {miss_nb}")
        die_study = die_study[~die_study[fieldname_study_img].isin(miss_nb)]
    elif die_study.shape[0] == gt.shape[0]:
        if is_assert_image_filename:
            if not assert_image_filename(die_study, gt):
                print(
                    "!!! inconsistent image filenames between the study and the ground truth"
                )
                import sys

                sys.exit(0)
    if verbose > 0:
        print(
            f"-- evaluate on {die_study.shape[0]} images ({gt.shape[0]} ground truth)"
        )
        print(
            f'-- number of dies is {len(die_study[fieldname_study_die].unique())} ({len(gt[fieldname_gt_die].unique())} ground truth)'
        )

    return evaluate_clustering(
        die_study[fieldname_study_die].to_list(), gt[fieldname_gt_die].to_list()
    )


def guess_from_path_and_evaluate(images, partition, gt_file):
    """
    Display performances from:
        images <list(str)>     the list of the paths
        partition <list(int)>  the die numbers attributed
        gt_file                path to the ground truth file
                                - 2 cols with [image_number; die_number]
                                - as many rows as images
    It guesses the "image_number" of the images from their path stem.
    """
    # find the *number* of images
    warning_several_numbers = False
    image_num_id = []
    for path in images:
        path = Path(path)
        numbers = re.findall(r"\d+", path.stem)
        if len(numbers) == 1:
            if numbers[0].isdigit():
                image_num_id.append(int(numbers[0]))
            else:  # the number is not an integer
                print(
                    f"-- one number identified in the stem of the paths, but it is not an integer:"
                )
                print(f"\t{path}")
                break
        elif len(numbers) == 0:
            print("-- No integer number found in the stem of the path")
            print(f"\t{path}")
            print("-- can't guess the ground truth, sorry")
            break
        else:  # several numbers
            if not warning_several_numbers:  # first time only
                print(f"-- {len(numbers)} numbers found in the stem of the path")
                print("-- I try to guess the right one to use")
                warning_several_numbers = True
                multiple_numbers = []
                for i in range(len(numbers)):
                    multiple_numbers.append([])
                print(f"-- I try with {len(multiple_numbers)} candidates per path")
            # if a path has more or less numbers than previous paths
            if len(numbers) != len(multiple_numbers):
                print(
                    f"I was expectig {len(multiple_numbers)} numbers from the first paths but this one has {len(numbers)}"
                )
                print(f"\t{path}")
                print("-- too complicated for me, sorry")
                break
            # add each number of the stem to a candidate list
            for i in range(len(numbers)):
                if numbers[i].isdigit():
                    # multiple_numbers[i].append(int(numbers[i]))
                    n = int(numbers[i])
                    # on ajoute que des nombres uniques
                    if n not in multiple_numbers[i]:
                        multiple_numbers[i].append(n)
                else:  # the number is not an integer
                    print(
                        f"-- one number ({numbers[i]}) identified in the stem of the paths is not an integer:"
                    )
                    print(f"\t{path}")
                    break

    # manage the case with several possible labels
    # keep the (first) list with the same length as
    # the number of labels (i.e dans 'partition')
    if warning_several_numbers and len(multiple_numbers) > 0:
        found_ok = 0
        for i in range(len(multiple_numbers)):
            if len(multiple_numbers[i]) == len(partition):
                image_num_id = multiple_numbers[i]
                found_ok += 1
        if found_ok == 0:
            print(
                "-- I did not found any valuable candidate for the numerical identifier of the images, sorry"
            )
        elif found_ok == 1:
            print(
                f"--   Found only one valuable candidate list of length {len(partition)}"
            )
        elif found_ok > 1:
            print(
                f"-- I found {found_ok} valuable candidates for the numerical identifier of the images from their path"
            )
            print(f"-- I arbitrary kept the last one: BE CAREFUL with the results!")

    if len(partition) == len(image_num_id):
        die_study_numbers = pd.DataFrame(
            {"die_number": partition, "image_filename": image_num_id}
        )
        gt = pd.read_csv(
            gt_file,
            sep=";",
            names=["image_number", "die_number"],
            dtype={"image_number": int, "die_number": int},
            header=None,
        )
        metrics = evaluate_die_study_from_dataframes(die_study_numbers, gt, verbose=1)
        # display_metrics(metrics, collection_name=Path(gt_file).stem)
        return metrics
    else:
        print(
            f"-- I found {len(partition)} coin images and {len(image_num_id)} ground truth"
        )
        print("-- don't know how to manage, sorry")
        return None
