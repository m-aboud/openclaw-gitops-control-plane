#!/usr/bin/env bash
set -euo pipefail

helm lint deploy/charts/demo-api
for env in dev staging prod; do
  echo "Rendering $env..."
  helm template demo-api deploy/charts/demo-api \
    -f deploy/environments/${env}/values.yaml \
    --namespace openclaw-${env} >/tmp/openclaw-${env}.yaml
done

echo "Validation complete."
