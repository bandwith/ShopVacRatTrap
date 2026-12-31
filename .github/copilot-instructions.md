# GitHub Copilot Instructions

See [`AGENTS.md`](../AGENTS.md) for repository-wide commands, package management (`uv`), external documentation references, and conventions.

## Hardware & Safety Constraints
- Keep mains inside the closed Atom Socket. The switch on the power cord is the emergency stop and must never depend on firmware; see `docs/getting-started/safety.md`.
- Only the trap sequence may switch the relay (`GPIO23`, or `GPIO7` on the AtomS3 Lite), and it must stay off at boot; see `docs/hardware/electrical.md`.
- The ESPHome configuration is `esphome/rat-trap.yaml` (packages in `esphome/packages/`).
