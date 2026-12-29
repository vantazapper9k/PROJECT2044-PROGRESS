# SlotLab

A lightweight GPU resource scheduling and job lifecycle engineering lab.

Part of **PROJECT 2044 — ZAPPERA Engineering Program**.

## Project Overview

SlotLab explores the fundamental engineering principles behind GPU resource scheduling, job execution, state management, and system reliability.

## Development Progress

| Milestone | Module | Status |
|---|---|---|
| K001 | First-Fit GPU Allocation | Implemented |
| K002 | Job Validation and Submission | Verification Pending |
| K003 | FIFO Queue and Resource Lifecycle | Verification Pending |
| K005 | State Machine and JSON Persistence | In Progress |
| K006 | Best-Fit Scheduling | Planned |

## Engineering Concepts

- GPU resource allocation
- First-fit scheduling
- Job validation and duplicate detection
- FIFO queues
- Resource accounting and invariants
- State transition validation
- Event logging
- JSON persistence
- Exception handling
- Fault injection
- Automated testing

## Repository Structure

```text
slotlab/
├── scheduler.py
├── jobs.py
├── engine.py
├── reconstruction.py
├── test_scheduler.py
├── K003_queue/
├── K005_state_machine/
├── .gitignore
└── README.md
```

## Technology Stack

- Python
- pytest
- JSON
- Git and GitHub

## Engineering Principles

- Validate before mutate.
- Preserve resource invariants.
- Reject invalid state transitions.
- Distinguish missing data from corrupted data.
- Verify behavior through automated tests.

## Current Limitations

This repository is an educational engineering lab, not a production GPU scheduler.

Physical GPU integration, distributed execution, concurrency control, and transactional persistence are not implemented.

## Next Milestones

- State machine verification
- Best-fit scheduling
- Scheduling policy comparison
- Independent implementation assessment
- Module integration

## Development Log

Started: December 2026

Status: Active Development

PROJECT 2044