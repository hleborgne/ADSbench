#!/bin/bash

# TODO: setup the path to the directory containing Paphos obv images
PAPHOS_OBV_IMAGE_DIR="paphos_obv/"

# create directory
mkdir -p paphoshard_obv

# assert the full directory is found
if [ ! -d "$PAPHOS_OBV_IMAGE_DIR" ]; then
  echo "$PAPHOS_OBV_IMAGE_DIR does not exist."
  echo "please set up the variable PAPHOS_OBV_IMAGE_DIR to the directory that contain Paphos obv images"
  exit
fi

# create symbolic links
while IFS= read -r line; do
  ln -s "../${PAPHOS_OBV_IMAGE_DIR}/${line}" "paphoshard_obv/${line}"
done < "paphoshard_obv_list.txt"