---
name: ossec-security-vps
id: 20260825T074507Z
tier: proposal
status: implemented
author: Morpheus
tags: [security, siem, hids, ossec, intrusion-detection, file-integrity]
links:
  - governance/system-constitution.md
  - research/insights/vps-brainclone-plus-index.md
---

# OSSEC Standalone HIDS -- Continuous Intrusion Detection for One Server

This public version keeps the problem, the choice and the reasons. The
configuration, schedules and thresholds of the running system stay private.

## Problem

A small server is often protected by point tools: a malware scanner that reads
file contents, a tool that bans addresses after failed logins, and periodic
rootkit scans. Each does one job well. Three gaps remain between them:

1. **No file integrity monitoring.** A changed system file, service definition
   or binary goes unnoticed until the next periodic scan.
2. **Log analysis reads one source.** A break-in that does not start with a
   guessed password leaves traces in several logs, and no tool reads them
   together.
3. **Rootkit detection is a snapshot.** Between two scans nobody looks.

A compromise that is found a day late has had a day to copy data and to cover
its tracks.

## Proposed Solution

Install OSSEC, an open-source host intrusion detection system, in local
(standalone) mode. It runs on one host without a database, a dashboard or
network traffic, and combines three functions:

| Function | What it closes |
|:--|:--|
| File integrity monitoring | Hashes of critical paths, with an alert on change |
| Log correlation | One set of rules over several system logs |
| Rootkit check | Repeats through the day instead of once |

Design rules:

- Watch security-critical paths only. Large library trees cost processor time
  and produce noise.
- Leave out folders that change all the time by design, such as logs and caches.
- Start in monitoring-only mode. Automatic blocking comes after a tuning period
  and needs a separate approval.
- Keep the existing tools. Overlap is cheap; replacing them is a later decision.
- Write a short daily summary for a person or an agent to read. An alert that
  nobody reads protects nothing.

### Alternatives Considered and Rejected

- **Wazuh (full SIEM):** several gigabytes of memory and three server processes,
  made for fleets of hosts. Too much for one server.
- **Elastic Security / ELK Stack:** detection logic must be built in-house.
- **Security Onion:** built for network monitoring, not for one host.
- **AIDE (file integrity only):** no log analysis, no rootkit check and no
  correlation, so two of the three gaps stay open.

### Done Definition

The service runs and restarts by itself; a test change to a watched file raises
an alert within one scan cycle; the daily summary is written and read; the
private machine blueprint is updated; the tuning period is over and reviewed.

## Impact

- **Positive:** the time until a tampered file is noticed falls from a day to
  one scan cycle, and events in different logs are read together. The integrity
  history also shows afterwards what changed and when.
- **Risk:** alert noise from the default rules, and processor load on large
  folder trees. Tuning and a narrow path list answer both.
- **Cost:** a few hundred megabytes of memory and no model tokens, because the
  rules are plain pattern matching.
- **Rollback:** stop, disable and remove the one service. No existing tool
  changes.

## Open Questions

1. Should it replace the separate rootkit scanners later, or stay beside them?
2. When is automatic blocking worth the risk of locking out the owner?
3. Who reads the daily summary, and how is a missed day noticed?

## Approval Gate

Approved and installed. The approval covered installation, monitoring and the
daily summary. It did not cover automatic blocking, the removal of existing
tools or changes to any agent profile.

## Cross-Links

- `governance/system-constitution.md` -- fleet governance.
- `research/insights/vps-brainclone-plus-index.md` -- the shared clone and its
  index, the knowledge this layer protects.
