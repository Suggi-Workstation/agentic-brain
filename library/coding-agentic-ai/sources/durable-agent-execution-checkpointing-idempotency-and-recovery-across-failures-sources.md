# Sources: Durable Agent Execution -- Safety Depends on Replayable State and Explicit Side-Effect Semantics

The source list of [durable-agent-execution-checkpointing-idempotency-and-recovery-across-failures.md](../durable-agent-execution-checkpointing-idempotency-and-recovery-across-failures.md).

1. Microsoft. "Durable Task for AI Agents." Official Azure Durable Task documentation on agent checkpoints, recovery, retries, and workflow patterns.
   https://learn.microsoft.com/en-us/azure/durable-task/sdks/durable-task-for-ai-agents [high]

2. Temporal Technologies. "Temporal Workflow." Official documentation on Event History, deterministic replay, Activities, and recovery.
   https://docs.temporal.io/workflows [high]

3. Amazon Web Services. "Determinism During Replay." AWS Durable Execution SDK Developer Guide.
   https://docs.aws.amazon.com/durable-execution/patterns/best-practices/determinism/ [high]

4. Amazon Web Services. "Idempotency and Retries." AWS Durable Execution SDK Developer Guide.
   https://docs.aws.amazon.com/durable-execution/patterns/best-practices/idempotency/ [high]

5. Stripe. "Idempotent Requests." Official API reference for key scope, result reuse, parameter comparison, and retention.
   https://docs.stripe.com/api/idempotent_requests [high]

6. Microsoft. "Durable Orchestrator Code Constraints." Official Azure documentation on event sourcing and deterministic replay.
   https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-code-constraints [high]

7. Microsoft. (2026). "Orchestration Versioning: Safe Deployments for Durable Orchestrations." Official Azure documentation.
   https://learn.microsoft.com/en-us/azure/durable-task/common/durable-orchestration-versioning [high]

8. Microsoft. (2026). "Handle External Events in Durable Orchestrations." Official Azure documentation for durable human and system callbacks.
   https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-external-events [high]

9. Temporal Technologies. "Versioning - Python SDK." Official documentation on worker versioning, patch markers, and replay testing.
   https://docs.temporal.io/develop/python/workflows/versioning [high]

10. Temporal Technologies. "Interrupt a Workflow Execution - Python SDK." Official documentation on cancellation, termination, cleanup, and activity heartbeats.
    https://docs.temporal.io/develop/python/cancellation [high]

11. Temporal Technologies. "Pre-production Testing." Official failure-injection and recovery-testing guidance.
    https://docs.temporal.io/best-practices/pre-production-testing [high]

12. Amazon Web Services. "Transactional Outbox Pattern." AWS Prescriptive Guidance on dual writes, outbox relay, ordering, and duplicate handling.
    https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html [high]

13. Garcia-Molina, H., and Salem, K. (1987). "Sagas." Proceedings of the 1987 ACM SIGMOD International Conference on Management of Data, 249-259.
    https://doi.org/10.1145/38713.38742 [high]

14. Burrows, M. (2006). "The Chubby Lock Service for Loosely-Coupled Distributed Systems." OSDI 2006, 335-350.
    https://research.google.com/archive/chubby-osdi06.pdf [high]

15. Anthropic. (2026). "Scaling Managed Agents: Decoupling the Brain From the Hands." Primary engineering case on external session logs and replaceable harnesses and sandboxes.
    https://www.anthropic.com/engineering/managed-agents [high]

16. Anthropic. (2025). "Effective Harnesses for Long-Running Agents." Primary engineering case on progress artifacts, incremental execution, and recovery across context windows.
    https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents [high]
