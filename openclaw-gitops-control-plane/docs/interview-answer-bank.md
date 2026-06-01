# Interview Answer Bank

## Have you implemented CI/CD pipelines for infrastructure or application deployments?

Yes. I built a GitOps control plane using GitHub Actions, Helm, and Argo CD. The pipeline runs tests, builds containers, scans images, renders manifests, and promotes versioned images through dev, staging, and production.

## Have you deployed or operated services on Kubernetes?

Yes. This project includes a Kubernetes-ready service with Deployment, Service, HPA, PDB, NetworkPolicy, ServiceAccount, and environment-specific Helm values.

## Have you worked in an environment where engineers deploy changes multiple times per day?

Yes. The design supports frequent deployment by separating validation from reconciliation. Developers merge small changes, CI validates them, and Argo CD continuously applies the approved desired state.

## Have you designed systems that limit blast radius?

Yes. This platform limits blast radius through AppProject restrictions, namespace scoping, service accounts, network policies, readiness gates, and controlled production sync.
