# HA Kubernetes & GitOps at the Edge

> **Case Study:** [https://irongatelab.com/blog/ha-kubernetes-gitops-k3s-rancher-fleet/](https://irongatelab.com/blog/ha-kubernetes-gitops-k3s-rancher-fleet/)  
> **Author:** Michael Samuelson ([linkedin.com/in/mikeyitguy](https://www.linkedin.com/in/mikeyitguy/))

3-Node K3s Control Plane + Longhorn Block Storage + Rancher Fleet

![Architecture Diagram](docs/architecture.png)

## Repository Layout
- `deploy/fleet.yaml` — Core sanitized reference implementation
- `docs/architecture.png` — High-level architecture diagram
- `tests/` — Unit tests executed in GitHub Actions CI
- `.github/workflows/ci.yml` — Automated verification pipeline

## Run Tests
```bash
python -m unittest discover -s tests -v
```
