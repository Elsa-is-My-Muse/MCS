# Architecture of the original offline model

[中文](ARCHITECTURE.md)

This document describes the implementation in this repository, not the MCS standard. All states, events and limits are custom teaching conventions.

## Layers

```text
JSON scenario / browser buttons
              |
              v
Fields, types, ranges and current-state checks
              |
              v
Session.apply: atomic update for one event
              |
              v
snapshot / history / summary
              |
              v
Terminal JSON / plot / event table
```

The [Python code](mcs_demo.py) uses only standard-library modules such as `argparse`, `json`, `math`, `dataclasses` and `pathlib`. Each generated [browser lab](demo.en.html) embeds its interface, model and three scenarios in one HTML file, without a CDN, backend, automatic network requests or local command execution.

The two browser languages are generated from the same template and model. Python and JavaScript are independent implementations with the same scenarios and report structure. A change to one implementation does not establish that the other is correct; model tests and browser checks are separate.

## States and accepted events

| State | Accepted events |
| --- | --- |
| idle | connect |
| connected | ready, stop, fault |
| ready | start, stop, fault |
| running | tick, stop, fault |
| stopped | reset |
| fault | reset |

- `connect`: enter connected.
- `ready`: enter ready; no physical check is implied.
- `start`: read requested power, compute effective power and enter running.
- `tick`: accumulate simulated time and energy; accepted only while running.
- `stop`: clear requested and simulated power, then enter stopped.
- `fault`: store a supplied fault label, clear both powers and enter fault.
- `reset`: clear fault and power, return to idle, preserve accumulated time and energy.

There are no automatic timeouts, handshakes, physical interlocks or implicit transitions. Only `tick` increases simulated time; other events consume none.

## Calculations

```text
simulated power kW = min(requested power, source limit, receiver limit)
energy increment kWh = simulated power kW * tick seconds / 3600
accumulated energy = sum of increments from accepted ticks
```

Power stays constant after start until stop or fault. There is no adjustment during a run, efficiency loss, SOC, voltage, current, temperature or battery model. The plot is a step display of event history, not a simulated physical transient.

All numerical inputs must be finite and positive. Power is at most `1000`; one tick at most `3600` seconds; total elapsed time at most `86400` seconds; at most `10000` events are accepted. These are **software input limits**, not equipment specifications or standard thresholds. Boolean values are rejected as numbers.

## Python API

```python
from software.mcs_demo import Config, Session

session = Session(Config(source_limit_kw=6, receiver_limit_kw=9))
session.apply({"type": "connect"})
session.apply({"type": "ready"})
session.apply({"type": "start", "requested_power_kw": 8})
session.apply({"type": "tick", "seconds": 300})
print(session.snapshot())  # running, 6 kW, 300 seconds, 0.5 kWh
```

- `Config`: frozen configuration; validates numerical values at construction.
- `Session.apply(event)`: validates an event, appends a successful record and returns its shallow copy; raises `DemoError` on rejection.
- `Session.snapshot()`: returns an independent dictionary of current values.
- `run_scenario(value)`: validates a complete scenario and returns a JSON-compatible object containing `config/history/summary`.
- `load_scenario(path)`: loads UTF-8 JSON up to 1 MiB, rejecting duplicate keys and nonstandard numbers.

These objects serve trusted, single-threaded teaching code. Public attributes and `history` expose mutable internal state; this is not a security API for isolating untrusted extensions. Use `apply` instead of assigning state directly. There are no thread-safety or real-time guarantees.

## Rejection behavior and invariants

Validation finishes before mutation. Rejected events do not change state, accounting or history length. Simulated power is zero after stop, fault or reset. Accumulated time and energy never decrease and survive reset. Create a new `Session` to clear totals.

The CLI completes the scenario in memory before exclusively creating the report file. Existing output files are preserved. An external failure during writing can still leave an incomplete new file; file transactions and crash recovery are not guaranteed.

## Further development

Contributions may add software validation, synthetic scenarios, result comparison and accessibility. State semantics must be synchronized across implementations, format documentation and tests. Keep private pins, interface tables, equipment addresses, private keys and standard text out of the project. A real protocol adapter requires a separate rights and safety review; renaming this model does not make it production charging software.
