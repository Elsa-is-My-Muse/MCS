#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Deterministic, hardware-free session model. No standard protocol is implemented."""
from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

MAX_INPUT_BYTES = 1024 * 1024
MAX_EVENTS = 10000
MAX_POWER_KW = 1000.0  # Arbitrary software input cap, NOT an equipment rating.
MAX_TICK_SECONDS = 3600.0
MAX_ELAPSED_SECONDS = 86400.0
MAX_REASON_LENGTH = 120
STATES = ("idle", "connected", "ready", "running", "stopped", "fault")
NORMAL_EVENTS = [
    {"type": "connect"}, {"type": "ready"},
    {"type": "start", "requested_power_kw": 8},
    {"type": "tick", "seconds": 60},
    {"type": "tick", "seconds": 60}, {"type": "stop"},
]


class DemoError(ValueError):
    """An input is invalid; a rejected event never changes model state."""


def fields(value: Any, required: set[str], optional: set[str], label: str) -> dict:
    if not isinstance(value, dict):
        raise DemoError(f"{label} must be an object")
    missing = required - value.keys()
    unknown = value.keys() - required - optional
    if missing or unknown:
        raise DemoError(f"{label}: missing={sorted(missing)}, unknown={sorted(unknown)}")
    return value


def number(value: Any, label: str, maximum: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise DemoError(f"{label} must be a finite number")
    try:
        result = float(value)
    except (OverflowError, ValueError) as exc:
        raise DemoError(f"{label} must be a finite number") from exc
    if not math.isfinite(result) or result <= 0 or result > maximum:
        raise DemoError(f"{label} must be > 0 and <= {maximum}")
    return result


@dataclass(frozen=True)
class Config:
    source_limit_kw: float = 12.0
    receiver_limit_kw: float = 9.0

    def __post_init__(self) -> None:
        for name in ("source_limit_kw", "receiver_limit_kw"):
            object.__setattr__(self, name, number(getattr(self, name), name, MAX_POWER_KW))

    @classmethod
    def from_dict(cls, value: Any) -> Config:
        values = fields(value, set(), {"source_limit_kw", "receiver_limit_kw"}, "config")
        return cls(**values)


class Session:
    """Single-threaded fictional state machine. Counters span the entire run."""

    def __init__(self, config: Config | None = None):
        if config is not None and not isinstance(config, Config):
            raise DemoError("config must be a Config")
        self.config = config or Config()
        self.state = "idle"
        self.requested_power_kw = 0.0
        self.actual_power_kw = 0.0
        self.elapsed_seconds = 0.0
        self.energy_kwh = 0.0
        self.fault_reason = ""
        self.history: list[dict] = []

    def snapshot(self) -> dict:
        return {
            "state": self.state,
            "requested_power_kw": self.requested_power_kw,
            "actual_power_kw": self.actual_power_kw,
            "elapsed_seconds": self.elapsed_seconds,
            "energy_kwh": self.energy_kwh,
            "fault_reason": self.fault_reason,
        }

    def apply(self, event: Any) -> dict:
        if len(self.history) >= MAX_EVENTS:
            raise DemoError(f"at most {MAX_EVENTS} events are allowed")
        if not isinstance(event, dict) or not isinstance(event.get("type"), str):
            raise DemoError("event.type must be a string")
        kind = event["type"]
        payload_fields = {"connect": set(), "ready": set(), "start": {"requested_power_kw"},
                          "tick": {"seconds"}, "stop": set(), "fault": {"reason"}, "reset": set()}
        if kind not in payload_fields:
            raise DemoError(f"unknown event: {kind}")
        fields(event, {"type"} | payload_fields[kind], set(), "event")
        allowed = {
            "connect": {"idle"}, "ready": {"connected"}, "start": {"ready"},
            "tick": {"running"}, "stop": {"connected", "ready", "running"},
            "fault": {"connected", "ready", "running"}, "reset": {"stopped", "fault"},
        }
        if self.state not in allowed[kind]:
            raise DemoError(f"{kind} is not allowed in state {self.state}")

        # Validate into local variables first, so failures are atomic.
        before = self.state
        state, requested, power = self.state, self.requested_power_kw, self.actual_power_kw
        elapsed, energy, reason = self.elapsed_seconds, self.energy_kwh, self.fault_reason
        if kind == "connect":
            state = "connected"
        elif kind == "ready":
            state = "ready"
        elif kind == "start":
            requested = number(event["requested_power_kw"], "requested_power_kw", MAX_POWER_KW)
            power = min(requested, self.config.source_limit_kw, self.config.receiver_limit_kw)
            state = "running"
        elif kind == "tick":
            seconds = number(event["seconds"], "seconds", MAX_TICK_SECONDS)
            if elapsed + seconds > MAX_ELAPSED_SECONDS:
                raise DemoError(f"elapsed time exceeds {MAX_ELAPSED_SECONDS} seconds")
            elapsed += seconds
            energy += power * seconds / 3600.0
        elif kind == "stop":
            state, requested, power = "stopped", 0.0, 0.0
        elif kind == "fault":
            reason = event["reason"]
            if not isinstance(reason, str) or not reason.strip() or len(reason) > MAX_REASON_LENGTH:
                raise DemoError("reason must contain 1..120 characters, not only whitespace")
            state, requested, power = "fault", 0.0, 0.0
        elif kind == "reset":
            state, requested, power, reason = "idle", 0.0, 0.0, ""
        self.state, self.requested_power_kw, self.actual_power_kw = state, requested, power
        self.elapsed_seconds, self.energy_kwh, self.fault_reason = elapsed, energy, reason
        record = {"index": len(self.history) + 1, "event": kind, "previous_state": before, **self.snapshot()}
        self.history.append(record)
        return dict(record)


def default_scenario() -> dict:
    return {"schema_version": 1, "name": "normal-demo", "config": {},
            "events": [dict(event) for event in NORMAL_EVENTS]}


def run_scenario(value: Any) -> dict:
    scenario = fields(value, {"schema_version", "name", "events"}, {"config"}, "scenario")
    if type(scenario["schema_version"]) is not int or scenario["schema_version"] != 1:
        raise DemoError("schema_version must be integer 1")
    name = scenario["name"]
    if not isinstance(name, str) or not name.strip() or len(name) > 120:
        raise DemoError("name must contain 1..120 characters, not only whitespace")
    events = scenario["events"]
    if not isinstance(events, list) or not 1 <= len(events) <= MAX_EVENTS:
        raise DemoError(f"events must be an array of 1..{MAX_EVENTS} items")
    session = Session(Config.from_dict(scenario.get("config", {})))
    for index, event in enumerate(events, 1):
        try:
            session.apply(event)
        except DemoError as exc:
            raise DemoError(f"event {index}: {exc}") from exc
    # An incomplete scenario is valid: final state is not an assertion of success.
    return {"schema_version": 1, "model": "fictional-offline-session-v1", "name": name,
            "notice": "Teaching simulation only; no protocol, hardware control or compliance claim.",
            "config": {"source_limit_kw": session.config.source_limit_kw,
                       "receiver_limit_kw": session.config.receiver_limit_kw},
            "history": session.history, "summary": session.snapshot()}


def _unique_pairs(pairs: list[tuple[str, Any]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise DemoError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_constant(value: str) -> None:
    raise DemoError(f"nonstandard JSON constant: {value}")


def load_scenario(path: Path) -> Any:
    with path.open("rb") as stream:
        raw = stream.read(MAX_INPUT_BYTES + 1)
    if len(raw) > MAX_INPUT_BYTES:
        raise DemoError(f"input exceeds {MAX_INPUT_BYTES} bytes")
    try:
        return json.loads(raw.decode("utf-8-sig"), object_pairs_hook=_unique_pairs,
                          parse_constant=_reject_constant)
    except (UnicodeError, ValueError, RecursionError) as exc:
        raise DemoError(f"invalid scenario JSON: {exc}") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", nargs="?", type=Path, help="UTF-8 JSON scenario; default: built-in normal demo")
    parser.add_argument("--output", type=Path, help="write a NEW JSON report; existing files are never overwritten")
    args = parser.parse_args(argv)
    try:
        result = run_scenario(load_scenario(args.scenario) if args.scenario else default_scenario())
        text = json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(text)
        else:
            print(text, end="")
        return 0
    except (DemoError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
