# Runbook: Roll Back a Failed Production Deployment

## Symptoms

- Argo CD application is degraded.
- Error rate exceeds SLO burn threshold.
- New pods fail readiness checks.
- Customer-facing latency increases after deployment.

## Immediate Actions

1. Confirm active image tag in production values.
2. Check Argo CD application health.
3. Review Kubernetes rollout status.
4. Revert the last GitOps manifest commit or promote the previous known-good image tag.
5. Sync the production Argo CD application.

## Commands

```bash
kubectl -n openclaw-prod rollout status deploy/demo-api
kubectl -n openclaw-prod rollout undo deploy/demo-api
argocd app sync demo-api-prod
argocd app wait demo-api-prod --health
```

## Post-Recovery

- Create incident note.
- Record bad image tag, failed commit, and detection time.
- Add missing test or policy gate before reattempting deployment.
