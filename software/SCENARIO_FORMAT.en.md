# Scenario and report format v1

[中文](SCENARIO_FORMAT.md)

This original format serves offline teaching. It is not a standard message or equipment protocol.

## Input envelope

```json
{
  "schema_version": 1,
  "name": "my-offline-demo",
  "config": {"source_limit_kw": 6, "receiver_limit_kw": 9},
  "events": [
    {"type": "connect"},
    {"type": "ready"},
    {"type": "start", "requested_power_kw": 8},
    {"type": "tick", "seconds": 300},
    {"type": "stop"}
  ]
}
```

| Field | Type | Constraint |
| --- | --- | --- |
| schema_version | Integer | Must be 1; Python rejects `true` and `1.0` |
| name | String | 1 to 120 characters, not only whitespace |
| config | Optional object | Only source_limit_kw and receiver_limit_kw |
| events | Array | 1 to 10000 events, processed in order |

The default source and receiver limits are `12` and `9` kW. Limits and requested power must be finite numbers in `(0, 1000]`. Strings, booleans, null, NaN and Infinity are rejected. All power values are fictional simulation inputs, not equipment parameters.

Unknown envelope, configuration and event fields are rejected. Input is UTF-8 JSON with an optional BOM. CLI files are limited to 1 MiB; duplicate keys, invalid encoding and nonstandard constants are rejected. The browser accepts only embedded scenarios and form values, not arbitrary user JSON. JavaScript cannot distinguish JSON `1` from `1.0` after parsing, so the implementations are not byte-identical general JSON validators.

## Event objects

| type | Additional required fields | Rule |
| --- | --- | --- |
| connect | None | idle only |
| ready | None | connected only |
| start | requested_power_kw | ready only; computes simulated power |
| tick | seconds | running only; finite number in `(0, 3600]` |
| stop | None | connected, ready or running |
| fault | reason | connected, ready or running; nonblank string up to 120 characters |
| reset | None | stopped or fault |

Total elapsed time cannot exceed `86400` seconds. Limits, illegal transitions and type errors reject the current event instead of silently skipping it or substituting zero. Accepted events remain in a model; an exception from `run_scenario` returns no partial report and creates no CLI output file.

## Output envelope and records

```text
schema_version: 1
model: fictional-offline-session-v1
name: input scenario name
notice: teaching / no equipment control notice
config: complete effective configuration
history: accepted event records
summary: final snapshot
```

Each history record includes `index` starting at 1, event type `event`, `previous_state` and the following snapshot fields:

| Field | Meaning |
| --- | --- |
| state | Current model state |
| requested_power_kw | Most recent start request; zero after stop, fault or reset |
| actual_power_kw | Effective simulated power, not a physical measurement |
| elapsed_seconds | Sum of accepted tick seconds, preserved by reset |
| energy_kwh | Sum of accepted tick energy, preserved by reset |
| fault_reason | Fault text, cleared by reset |

Reports have no wall-clock timestamps or random values. Equal inputs produce deterministic model results. Floating-point text and final displayed digits are not guaranteed to be byte-identical across languages; use numerical tolerances.

## Reproducible examples

- [Normal](examples/normal_session.json): 8 kW, two 60-second ticks, then stop.
- [Power-limited](examples/power_limited.json): request 8 kW, source limit 6 kW, advance 300 seconds, then stop.
- [Fault recovery](examples/fault_recovery.json): 8 kW for 30 seconds, fault and reset, then 4 kW for 60 seconds and stop.
- [Reference summaries](examples/expected_results.json): final summaries for comparison, not scenario input.

Scenarios need not end in stopped. A scenario ending in connected or running can succeed. Inspect `summary.state`; a success exit code does not establish equipment safety. UI translation does not translate JSON keys, state names, event types or scenario names.
