# Runbook: Argo CD Sync Failed

## Common Causes

- Invalid Helm values
- Missing namespace permission
- Policy violation
- Image pull failure
- Kubernetes API schema mismatch

## Triage

```bash
argocd app get demo-api-prod
argocd app diff demo-api-prod
kubectl -n openclaw-prod get events --sort-by=.lastTimestamp
```

## Resolution

- Fix manifest or values file in Git.
- Avoid manual cluster drift unless emergency recovery is required.
- Re-sync through Argo CD after merge.
