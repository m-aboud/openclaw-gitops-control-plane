# Deployment Strategy

OpenClaw GitOps Control Plane uses pull-based deployment. CI validates and publishes artifacts, while Argo CD reconciles cluster state from Git.

## Promotion Model

1. Feature branch opens a pull request.
2. CI validates application, Helm, and policy controls.
3. Merge updates desired state.
4. Dev and staging can auto-sync.
5. Production sync requires approval or controlled automation.

## Why GitOps

- Git becomes the audit log.
- Rollback is a commit revert.
- Cluster access is reduced.
- CI does not need broad production credentials.
- Drift is visible and recoverable.
