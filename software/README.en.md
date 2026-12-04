# Runnable software and learning material

[中文](README.md)

This directory contains two kinds of executable code: an **original offline teaching model** and **project maintenance tools**. It does not contain board firmware, a complete MCS stack, board drivers or equipment control.

## Try the lab before reading the code

1. Open the [offline lab](demo.en.html) and select **Replay scenario**. Python, a server and a network connection are unnecessary.
2. Switch between normal, power-limited and fault-recovery examples, or manually connect, mark ready, start, advance time, stop, inject a simulated fault and reset.
3. Inspect state changes, the power plot, accumulated energy and event history using the [quick start](QUICKSTART.en.md).
4. Read the [architecture](ARCHITECTURE.en.md), [scenario format](SCENARIO_FORMAT.en.md) and [testing guide](TESTING.en.md) before changing a software-only example.

## Command line

From the repository root, with Python 3.10+:

```sh
python -m software.mcs_demo
python -m software.mcs_demo software/examples/power_limited.json
python -m software.mcs_demo software/examples/fault_recovery.json
python -m unittest discover -s tests -v
```

Only the standard library is used. The code does not read private directories or connect to serial ports, CAN, network interfaces or equipment. See [mcs_demo.py](mcs_demo.py). Both browser languages use the same JavaScript model and scenarios; Python independently implements the same scenario and report structure. Calculations remain in local memory.

## Files

| File | Purpose |
| --- | --- |
| [demo.html](demo.en.html) | Standalone interactive lab; also available in Chinese |
| [mcs_demo.py](mcs_demo.py) | State machine, validation, accounting and CLI |
| [normal_session.json](examples/normal_session.json) | A complete normal run |
| [power_limited.json](examples/power_limited.json) | Request above the simulated source limit |
| [fault_recovery.json](examples/fault_recovery.json) | Fault during a run, reset and another run |
| [expected_results.json](examples/expected_results.json) | Reference final summaries, not scenario inputs |
| [test_mcs_demo.py](../tests/test_mcs_demo.py) | Reproducible model and CLI tests |

See the [development guide](../docs/DEVELOPMENT.en.md) for maintenance tools and the [inventory](../docs/SOFTWARE_INVENTORY.en.md) for what was originally missing.

## Boundaries

The model was written independently for teaching; it was not recovered from private hardware firmware. States, events and all numerical inputs are fictional conventions. They do not specify a real MCS process, standard messages or standard timing. Stop and fault have no physical protection function. See [safety](../SAFETY.en.md).
