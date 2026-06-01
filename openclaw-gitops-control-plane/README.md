# OpenClaw GitOps Control Plane

A production-grade GitOps reference platform demonstrating how modern infrastructure teams ship safely to Kubernetes multiple times per day using **GitHub Actions, Argo CD, Helm, Kustomize-style overlays, progressive delivery, policy gates, image scanning, signed release metadata, and environment promotion workflows**.

This repository is designed as a portfolio-grade Staff / Senior Infrastructure Engineering project. It directly demonstrates CI/CD maturity, Kubernetes operations, cloud-native delivery, least-privilege deployment controls, auditability, and production release discipline.

---

## What This Proves

| Capability | Evidence in this repo |
|---|---|
| CI/CD pipelines | GitHub Actions build, test, scan, package, and release workflow |
| Kubernetes operations | Helm chart, Argo CD Applications, RBAC, HPA, PDB, NetworkPolicy |
| Production deployments | Dev/staging/prod environment separation and promotion model |
| Multiple releases per day | GitOps pull-based sync model with automated image promotion |
| Least privilege | Argo CD project restrictions, namespace scoping, service accounts |
| Security gates | Trivy scanning, policy-as-code, signed artifact metadata pattern |
| Blast-radius reduction | AppProject constraints, namespaces, network policies, deployment rings |
| Operational readiness | Runbooks, rollback procedure, deployment checklist, incident notes |

---

## Reference Architecture

```text
Developer Commit
      |
      v
GitHub Actions
  - lint/test
  - build image
  - scan image
  - package Helm chart
  - update GitOps manifest
      |
      v
Git Repository as Source of Truth
      |
      v
Argo CD Control Plane
      |
      +--> dev namespace
      +--> staging namespace
      +--> prod namespace
      |
      v
Kubernetes Workloads
  - Deployment
  - Service
  - HPA
  - PDB
  - NetworkPolicy
  - ServiceMonitor
```

---

## Repository Layout

```text
.
├── apps/demo-api/                 # Production-style FastAPI service
├── deploy/charts/demo-api/         # Helm chart
├── deploy/environments/            # Dev, staging, prod values
├── argocd/applications/            # Argo CD Application definitions
├── argocd/projects/                # Argo CD AppProject boundaries
├── policy/                         # Kyverno and OPA policy examples
├── runbooks/                       # Rollback, failed sync, stuck rollout
├── security/                       # Threat model and deployment security model
├── scripts/                        # Local validation and promotion helpers
└── .github/workflows/              # CI/CD pipeline
```

---

## Quick Start

### 1. Run the API locally

```bash
cd apps/demo-api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --reload
```

Test:

```bash
curl http://localhost:8000/healthz
curl http://localhost:8000/readyz
curl http://localhost:8000/version
```

### 2. Validate the Helm chart

```bash
./scripts/validate.sh
```

### 3. Render production manifests

```bash
helm template demo-api ./deploy/charts/demo-api \
  -f ./deploy/environments/prod/values.yaml \
  --namespace openclaw-prod
```

### 4. Install Argo CD application

```bash
kubectl apply -f argocd/projects/platform-apps.yaml
kubectl apply -f argocd/applications/demo-api-prod.yaml
```

---

## CI/CD Flow

```text
Pull Request
  -> lint
  -> unit tests
  -> Docker build
  -> vulnerability scan
  -> Helm validation
  -> policy validation
  -> merge approval
  -> image tag update
  -> Argo CD sync
```

The production deployment path is intentionally GitOps-based. CI does not directly mutate the cluster. It updates desired state, and Argo CD reconciles the environment.

---

## Environment Strategy

| Environment | Purpose | Sync Policy | Replicas | Risk Level |
|---|---|---:|---:|---|
| Dev | Fast feedback | Automated | 1 | Low |
| Staging | Production-like validation | Automated with prune | 2 | Medium |
| Prod | Controlled production | Manual or approved auto-sync | 3+ | High |

---

## Security Design

Key controls:

- Argo CD AppProject restricts allowed namespaces and repositories.
- Kubernetes service accounts are namespace-scoped.
- NetworkPolicy blocks unnecessary east-west traffic.
- Readiness/liveness probes reduce bad rollout impact.
- HPA and PDB improve resilience during scaling and maintenance.
- Image scan blocks critical vulnerabilities.
- Policy-as-code prevents privileged containers and mutable latest tags.

---

## Portfolio Interview Answer

> I built a GitOps control plane using GitHub Actions, Helm, and Argo CD. The pipeline validates code, scans images, renders manifests, and promotes changes through dev, staging, and production using Git as the source of truth. I added blast-radius controls through namespace scoping, Argo CD AppProjects, RBAC, NetworkPolicies, HPA, PDB, and policy-as-code gates.

---

## Suggested GitHub Topics

```text
gitops argocd kubernetes helm cicd platform-engineering sre devops terraform cloud-native security
```
