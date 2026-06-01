#!/usr/bin/env bash
set -euo pipefail

ENVIRONMENT=${1:?Usage: promote-image.sh <dev|staging|prod> <image-tag>}
IMAGE_TAG=${2:?Usage: promote-image.sh <dev|staging|prod> <image-tag>}
VALUES_FILE="deploy/environments/${ENVIRONMENT}/values.yaml"

if [[ ! -f "$VALUES_FILE" ]]; then
  echo "Unknown environment: $ENVIRONMENT" >&2
  exit 1
fi

python - <<PY
from pathlib import Path
p = Path("$VALUES_FILE")
text = p.read_text()
lines = text.splitlines()
out = []
inside_image = False
for line in lines:
    if line.startswith("image:"):
        inside_image = True
    elif line and not line.startswith(" "):
        inside_image = False
    if inside_image and line.strip().startswith("tag:"):
        out.append('  tag: "$IMAGE_TAG"')
    else:
        out.append(line)
p.write_text("\n".join(out) + "\n")
PY

echo "Updated ${VALUES_FILE} to image tag ${IMAGE_TAG}"
