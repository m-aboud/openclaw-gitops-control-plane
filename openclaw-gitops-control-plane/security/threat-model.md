# Threat Model

## Protected Assets

- Production Kubernetes workloads
- GitOps manifests
- Container images
- Argo CD project permissions
- Deployment credentials

## Key Threats and Controls

| Threat | Control |
|---|---|
| Compromised CI token deploys to prod | Pull-based GitOps; CI does not directly mutate cluster |
| Privileged container deployed | Policy-as-code and restricted securityContext |
| Accidental prod deployment | Environment-specific values and AppProject namespace constraints |
| Image tag overwritten | Immutable tags; latest tag policy denied |
| Excessive blast radius | Namespaces, NetworkPolicy, AppProject destination limits |
