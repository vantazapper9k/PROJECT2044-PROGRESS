# GPU Queue Engine

A Python-based simulation of GPU job scheduling and resource management.

## Features

- FIFO job scheduling using deque
- Resource allocation and release
- Duplicate job ID prevention
- Invalid request rejection
- Duplicate completion prevention
- Resource conservation checks

## Engineering Concepts

- Head-of-Line Blocking
- Resource Lifecycle
- Defensive Programming
- System Invariants
- Test Isolation
- Fault Injection

## Resource Invariant

Available GPU + Allocated GPU = Total GPU

The simulated system maintains a fixed capacity of six GPUs.

## Limitations

- Single resource pool
- In-memory global state
- No persistence or concurrency control
- No physical GPU integration

## Verification

A pytest suite covering ten test cases is included.