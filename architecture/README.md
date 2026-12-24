# Conceptual reference architecture

![PAM dependency reference](upgrade-reference.png)

The diagram represents functional boundaries, not authoritative connections, ports, install order or a customer architecture. Before an upgrade, inventory both present and intended architecture; during migration compare them and retain a single authoritative service state with approved transitions.

| Layer | Baseline evidence | Candidate target evidence |
|---|---|---|
| User access and integrations | Login paths, identity source, app ownership, dependency mapping | Authorized authentication, expected access denied to unauthorized test roles, integration acceptance |
| PVWA | Portal health, configuration baseline, certificates and clients | Authorized portal access, Safe visibility and audit event |
| CPM | Supported platforms, backlog, test account results | Authorized test verify/change/reconcile workflow per platform, backlog within accepted baseline |
| PSM | Supported connection components, session success and recording | Approved test session, recording and playback permission |
| CP/CCP | Application identity and permitted retrieval workflow | Authorized test retrieval and denial for deliberately unauthorized identity; no secrets in evidence |
| Digital Vault & recovery | Topology and replication health, protected recovery artifacts | Validated service health, replication and controlled recovery readiness |

Before proposing a release transition, document exactly what each component depends on. Check the supported compatibility tables, security requirements, release lifecycle and exceptions for the real installed versions. No proposed version number alone proves suitability.

**Migration caveat:** A parallel target environment is only a conceptual option. A supported migration method and explicit data ownership boundary are mandatory. Do not improvise Vault cloning, dual-write, reverse synchronization or recovery from snapshots.
