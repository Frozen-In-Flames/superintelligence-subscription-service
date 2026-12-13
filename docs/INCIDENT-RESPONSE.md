# Incident Response Runbook
1. Detect: Prometheus alerts, audit log anomalies, provider error rates.
2. Triage: severity, affected tenants, data classes; preserve audit logs.
3. Contain: disable affected provider module or tenant keys; scale to zero if needed.
4. Eradicate and recover: patch, rotate secrets, redeploy from signed image.
5. Notify: agency customer contacts per contract timelines; document timeline.
6. Lessons learned within 5 business days; update controls mapping.
