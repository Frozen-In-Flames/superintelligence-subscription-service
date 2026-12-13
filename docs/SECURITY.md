# Security
- Encryption in transit: TLS 1.2+ at ingress/load balancer; HSTS required.
- Encryption at rest: cloud encrypted volumes and PostgreSQL storage encryption required in deployment.
- Cryptography: use FIPS 140-3 validated modules provided by the deployment platform (cloud KMS/TLS terminators); application code implements no custom cryptography.
- Authentication: OAuth2/OIDC with JWT validation in production; secrets in operator secret manager, never in repo.
- RBAC and tenant isolation enforced in service/access.py; audit logging on route and access decisions.
- Vulnerability scanning: compliance/scan.sh (pip-audit/bandit when available, dependency inventory always).
- SBOM: compliance/sbom.json (SPDX-style inventory generated from source tree).
- Supply chain: pinned base image python:3.12-slim, no third-party Python dependencies in service code (stdlib only), reducing attack surface.
- Data residency: deploy in agency-approved cloud regions; tenant data isolated by tenant key in metering/audit/access.
