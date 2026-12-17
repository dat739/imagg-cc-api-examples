#!/bin/sh
# Usage: IMAGG_API_KEY=... ./upload.sh picture.png
set -eu
curl --fail-with-body --silent --show-error \
  -X POST https://api.imagg.cc/v1/images \
  -H "Authorization: Bearer ${IMAGG_API_KEY}" \
  -F "image=@${1}" |
  sed -n 's/.*"url":"\([^"]*\)".*/\1/p'
