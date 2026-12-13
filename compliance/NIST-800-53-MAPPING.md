# NIST SP 800-53 Control Mapping (implemented subset, evidence in repo)
| Control | Implementation | Evidence |
|---|---|---|
| AC-2 Account Management | Tenant/user roles admin/operator/viewer | service/access.py, tests |
| AC-3 Access Enforcement | RBAC check before routing, permission denial tested | tests/test_service.py |
| AC-4 Information Flow | Tenant isolation in metering and access checks | metering isolation test |
| AU-2/AU-3 Audit Events | Audit entries for route and access decisions | service/router.py, service/access.py |
| AU-6 Audit Review | Usage endpoint per tenant | service/server.py /usage |
| CM-6 Configuration Settings | Container and Kubernetes manifests, resource limits | Dockerfile, infra/k8s |
| IA-2 Identification/Authentication | OAuth2/JWT production requirement, demo claims check | README, service/server.py |
| SC-8 Transmission Confidentiality | TLS required at ingress, documented operator requirement | docs/SECURITY.md |
| SC-13 Cryptographic Protection | FIPS-validated modules via platform TLS (see SECURITY.md) | docs/SECURITY.md |
| SC-28 Protection at Rest | Encrypted volumes/database requirement documented | docs/SECURITY.md |
| SI-2 Flaw Remediation | Vulnerability scan script and SBOM generation | compliance/scan.sh, sbom.json |
| CP-2 Contingency Plan | Incident response runbook | docs/INCIDENT-RESPONSE.md |
| SI-12 Information Handling | Records retention policy | docs/RETENTION.md |
Not claimed: controls beyond this subset. Full authorization requires agency assessment.
