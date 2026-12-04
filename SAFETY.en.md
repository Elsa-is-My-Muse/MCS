# Software safety and usage boundaries

[中文](SAFETY.md)

The public material contains an offline teaching model, visual pages and maintenance tools. It **does not connect to or control charging equipment**. It provides no target firmware, real protocol stack, physical power control or safety protection.

- States, events and limits are custom teaching conventions, not standard clauses, equipment specifications or safety thresholds.
- `stop` and `fault` only set in-memory simulated power to zero; they cannot switch power hardware or provide physical protection.
- There are no physical interlocks, real-time scheduling, concurrency protection, authentication, key management or equipment fault detection. Do not connect this model to equipment.
- Floating-point simulated energy is unsuitable for billing, control or safety decisions. A successful process exit does not establish a safe device state.
- Passing tests establish only tested software behavior, not equipment, protocol or system compliance.
- Keep equipment credentials, private keys, customer data, standard text and hardware-derived material out of the project.
- Serve only an allowlisted clean export over HTTP, never the mixed local workspace root.
- Evaluate disclosure risk when modifying the allowlist, pages or exporter. Automatic checks do not replace human review.
- Review contributed code before running it. Editable source does not establish suitability for high-risk systems.

For suspected disclosure or a vulnerability, follow [SECURITY.md](SECURITY.en.md). Do not paste sensitive material into a public Issue. Both languages describe the same software boundaries.
