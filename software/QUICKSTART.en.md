# Run the offline software example in ten minutes

[中文](QUICKSTART.md)

Goal: complete an inspectable model run without hardware, standards files or external packages. All power values and states are fictional teaching data.

## Using the browser

Open [demo.html](demo.en.html) directly. A server is unnecessary.

1. The normal scenario is selected. Click **Next event** to move from `idle` to `connected`.
2. Execute ready and start; simulated power becomes 8 kW.
3. After two time advances, elapsed time is 120 seconds and energy is approximately 0.266667 kWh.
4. Execute stop. Power returns to zero and the final state is `stopped`.
5. Expand **View / copy full report JSON** to copy the complete run.

**Replay scenario** creates a fresh model and executes the selected preset from the beginning. Changing presets or selecting **Load / restart** also discards the current in-memory run. Closing the page loses its state.

## Using Python

Open a terminal in the public project directory:

```sh
python --version
python -m software.mcs_demo
python -m software.mcs_demo software/examples/normal_session.json
```

Python 3.10+ is required. On Windows, replace `python` with `py -3` if that is how Python is installed.

| Scenario | Final state | Elapsed seconds | Energy kWh | Final power kW |
| --- | --- | --- | --- | --- |
| normal_session | stopped | 120 | 0.2666666667 | 0 |
| power_limited | stopped | 300 | 0.5 | 0 |
| fault_recovery | stopped | 90 | 0.1333333333 | 0 |

These are calculated example results, not equipment ratings. See the [reference summaries](examples/expected_results.json) for full precision and other fields.

## Save a report to a new file

```sh
python -m software.mcs_demo software/examples/power_limited.json --output dist/my-first-report.json
```

Create the `dist` directory first, for example by running `python tools/export_public.py`. The CLI does not create parent directories and **refuses to overwrite an existing file**. Choose a new name if a report already exists. Reports are generated output, not public source files; `dist/` is ignored.

The success exit code is `0`; errors return `2` and are written to stderr. Invalid scenarios do not produce a false success report. Event errors identify the failing event number. A valid scenario may end before `stopped`, so exit code `0` means the input executed successfully, not that a session has stopped or equipment is safe.

## Manually check power limiting and faults

Set source limit to `6`, receiver limit to `9` and requested power to `8`, then click **Create new run**. Connect, mark ready and start: power is `min(8, 6, 9) = 6` kW. Advancing `300` seconds produces `0.5` kWh.

Select **Inject simulated fault**: power becomes zero and further time advances are disabled. Reset returns to idle. **Reset preserves accumulated time and energy**; the next connected run continues the totals. Creating a new run clears them. Source and receiver limits are read when creating a run, requested power at start, and time on each advance.

Manual actions leave preset replay mode so that two event sequences cannot be mixed. Reload a preset to resume guided replay.

## Common questions

- Markdown opens as text: use the embedded reader on the [portal](../index.en.html).
- A button is disabled: that event is invalid in the current state; time cannot advance before start.
- Changed limits have no effect: create a new run before continuing.
- Connecting real equipment: this project provides no such function; do not connect the teaching model to power equipment.
- Last digits differ: calculations use floating point, displays are formatted and tests compare numbers with tolerance.
- Switching languages: use **中文** or **English** on the page. The lab opens the corresponding language with a fresh run; JSON keys, events and calculations remain the same.
