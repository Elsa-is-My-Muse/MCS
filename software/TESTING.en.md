# Testing, reproduction and known limits

[中文](TESTING.md)

## Run the Python tests

```sh
python -m unittest discover -s tests -v
```

Run only model tests:

```sh
python -m unittest discover -s tests -p test_mcs_demo.py -v
```

No private hardware, standard text or third-party package is required. CI covers Windows / Linux with Python 3.10 / 3.13. A workflow file alone does not establish that a given revision passed; inspect that revision's actual Actions results.

## Coverage

| Area | Evidence |
| --- | --- |
| State transitions | All 6 states by 7 event types, acceptance and rejection |
| Power and accounting | Minimum of request, source and receiver; tick integration and totals |
| Fault and reset | Zero power, blocked ticks and preserved totals |
| Input limits | Unknown fields, invalid states, booleans, nonfinite numbers, event / time limits |
| Rejection atomicity | State, history and totals unchanged after rejected events |
| JSON loading | Duplicate keys, invalid encoding / syntax, size limit and BOM |
| CLI | Module and script entry points, exit codes and refusal to overwrite |
| Example regression | Three scenarios match reference summaries; browser scenarios match the JSON files |

See [model tests](../tests/test_mcs_demo.py), [maintenance tests](../tests/test_tools.py) and [bilingual generation tests](../tests/test_bilingual.py). These test software behavior, not protocol certification or equipment.

## Browser acceptance checks

Open the [lab](demo.en.html) and repeat the checks in both UI languages:

1. Replay all three scenarios. Normal, power-limited and fault-recovery energy values are respectively 0.2666666667, 0.5 and 0.1333333333 kWh.
2. Step replay and full replay produce equal final summaries and complete event tables.
3. Manually set limits / request to 6 / 9 / 8 kW, create a run, connect, mark ready and start; power is 6 kW.
4. A simulated fault disables time advancement. Reset allows reconnection and preserves accumulated energy.
5. Invalid input produces an error without changing the model or history.
6. At phone width the page does not overflow; the event table scrolls within its own container.
7. There are no script errors, automatic external requests or private-file requests.
8. Portal language switching opens the corresponding translated document. Lab language switching starts a fresh run with the same model and scenario definitions.

The standard-library suite does not launch a browser. Optional local browser automation may compare both UI languages with Python; Playwright is not a project runtime dependency.

## Known limits

- No real MCS protocol, messages, timing, handshake, authentication, drivers or equipment communication.
- No safety interlocks, physical fault diagnosis, real-time scheduling, concurrency, power-loss recovery or persistent sessions.
- Fixed simulated power; no voltage, current, SOC, temperature, efficiency or physical dynamics.
- Floating-point accounting is unsuitable for billing or safety decisions; display formatting does not change totals.
- Python and JavaScript are independent implementations, validated only for tested inputs and behavior.
- The browser does not import arbitrary files, connect to equipment or run system commands; copy report text to save it.
- No server or local storage; closing the page discards the run.
- Automated publication checks do not replace human review. Standards, drawings and hardware-derived data remain private.
