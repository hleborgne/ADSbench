#!/bin/bash

# TODO: setup the path to the directory containing Paphos rev images
PAPHOS_REV_IMAGE_DIR="paphos_rev/"

# create directory
mkdir -p paphoshard_rev

# assert the full directory is found
if [ ! -d "$PAPHOS_REV_IMAGE_DIR" ]; then
  echo "$PAPHOS_REV_IMAGE_DIR does not exist."
  echo "please set up the variable PAPHOS_REV_IMAGE_DIR to the directory that contain Paphos rev images"
  exit
fi

# create symbolic links
while IFS= read -r line; do
  ln -s "../${PAPHOS_REV_IMAGE_DIR}/${line}" "paphoshard_rev/${line}"
done < "paphoshard_rev_list.txt"