# Super-Intelligence Subscription Service

One subscription connecting multiple intelligence providers through a super-app shell, built onto the vendor-module-superapp-shell and cross-agency-data-model-consolidation-tool infrastructure. A product a shared-services procurement channel can sell to agency customers: one fee, one identity, one audit trail, many modules.

No endorsement or affiliation is claimed with any agency or provider named.

## Ownership model

Frozen In Flames LLM, the owned model of Aries Drake Hilton, is a first-class provider in the router with no third-party dependency and no imported guardrails. Third-party APIs (OpenAI, Anthropic, Google Gemini, Mistral AI, Cohere) are optional modules a customer enables with customer-supplied keys, clearly labeled, with provider policy layers documented before enablement (guardrail transparency in `service/providers.py`).

## Architecture

- Super-app shell modules per provider, manifest-style registry in `service/providers.py`.
- Routing engine (`service/router.py`): task-based selection, owned model preferred when capable, otherwise cost/latency score; cost and latency accounting per request.
- Subscription tiers and billing state machine (`service/billing.py`): starter, agency, enterprise; Stripe test-mode checkout payload; PayPal follows the same state machine.
- Tenant and agency isolation, RBAC, permission denial, audit trail (`service/access.py`).
- Usage metering per tenant; admin usage endpoint.
- API server (`service/server.py`): POST /route, GET /usage, GET /providers, GET /healthz. OAuth2/JWT in production; demo token claims checked for tenant and role.
- Data: PostgreSQL via compose; encryption in transit and at rest is a deployment requirement documented for operators.
- Infrastructure: Docker, compose with Prometheus and Grafana, Kubernetes deployment with horizontal pod autoscaling, Terraform cloud variable covering AWS, Azure, GCP, and Oracle.

## Shared-services alignment

Consolidated procurement is the problem this solves: agencies stop buying separate stacks per vendor. Modules plug into one shell with shared identity, metering, billing, and audit, the same consolidation pattern as the data-model tool. Cloud deployment targets the established government cloud providers.

## Proof

7 tests pass: owned-first routing, task routing, no-provider rejection, metering isolation, billing state machine, permission denial, guardrail transparency. Live demo routes tasks in browser with metering. Proof video in `proof/`.

## Honest limits

Live third-party calls require customer-supplied keys; without keys, recorded mock responses are returned and labeled. Billing is test-mode integration code, not live charges. Owned-model responses in this service layer are routed to the model endpoint; model quality is measured in its own repository. Production deployment requires operator secrets management, TLS, and database migrations.

## Federal standards readiness

Section 508/WCAG: accessibility tests in tests/test_accessibility.py (language, labels, skip link, focus visible, live region). NIST SP 800-53 mapping in compliance/NIST-800-53-MAPPING.md. FedRAMP readiness documentation in docs/FEDRAMP-READINESS.md, honest status: readiness, not authorization. FIPS-validated crypto via platform modules, encryption in transit/at rest, audit logging, RBAC, vulnerability scanning (compliance/scan.sh), SBOM (compliance/sbom.json), tenant isolation, records retention, incident response runbook in docs/.

## Real adapters and UVP bundle

`service/adapters.py` implements documented request/response shapes for OpenAI, Anthropic, Gemini, Mistral, and Cohere, plus the owned model; contract tests in `tests/test_adapters.py` verify recorded fixtures per provider. Live calls execute only on customer-supplied keys. `service/uvp.py` holds the UVP routing table and bundled subscription: OneGov Intelligence Bundle, $499/month, all six providers, per-request token and cost metering, owned-model requests at zero marginal provider cost. Architecture reuses the vendor-module-superapp-shell pattern: shell, module registry, permission-gated bridge, tenant isolation, audit.

## Provider proof run and mission-ready checklist (Dec 12, 2026)

One router call per provider with metering: `proof/provider-proof-video.mp4` and `proof/provider-proof-results.json`. Vault and secure routes were checked for customer keys; no API keys were found for OpenAI, Anthropic, Gemini, Mistral, or Cohere, so those modules returned labeled mock-recorded responses and live calls remain key-gated. The owned model routed at zero marginal provider cost. No key values appear in the video, logs, repository, or git history; secrets scans of worktree and history are clean. Security hardening, SBOM refresh, access-control and audit verification, and the GSA-standards checklist with evidence links are in `docs/MISSION-READY-CHECKLIST.md`.
