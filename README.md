# SlotLab

A lightweight GPU resource scheduling lab.

## Current Features

- First-fit GPU allocation
- Duplicate job ID detection
- Positive integer request validation
- Input list preservation

## Example

    allocate([3, 7, 9], 5)
    # (1, [3, 2, 9])

## Design Decisions

- First-fit selects the first eligible server.
- A copied list prevents unintended input mutation.
- Invalid requests raise ValueError.

## Complexity

- Time: O(n)
- Additional space: O(n)

## Verification Status

- Full test suite: pending
- Fault injection verification: pending

## Limitations

- Single-node allocation only
- No persistent storage
- No concurrent request handling
- No physical GPU integration

## Roadmap

- Job validation
- Queue management
- Best-fit scheduling
- Persistent job state
