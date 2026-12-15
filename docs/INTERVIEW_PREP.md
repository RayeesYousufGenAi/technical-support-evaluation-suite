# Interview Preparation — `technical-support-evaluation-suite`

- **Category:** Customer Support and Voice AI
- **Target Role:** Technical Support Expert
- **Architecture:** Keyword/severity L1/L2 ticket triage and SLA assignment.
- **Key Design Decision:** Routing outage/500/payment-failure tickets immediately to P1 L2 escalation.
- **Testing & Quality:** Automated unit/integration tests run offline without paid API keys (`1/1` passing).
- **Limitations:** Baseline deterministic heuristics are designed for reproducible benchmarking and should be paired with human expert review in production.
- **Common Interview Question:** *How would you extend `technical-support-evaluation-suite` for production scale?* Add persistent storage (PostgreSQL), async worker queues, configurable rubric weights, and human-in-the-loop audit logs.
