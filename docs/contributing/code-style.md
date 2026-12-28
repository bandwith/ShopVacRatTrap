# Code Style

[prek](https://prek.j178.dev) formats and checks files when you commit. This page covers what it cannot check. When in doubt, copy the style of the code around your change.

## Everywhere

- Delete code that nothing uses.
- Comments say **why**, not what.
- Keep one source for each fact, and link to it.

## Python

`ruff` formats and lints, with lines up to 100 characters. Use type hints, and a docstring wherever the name does not say it all. Prefer the standard library to a new package.

## ESPHome

- Two spaces of indentation. The entry points are in `esphome/`, shared parts in `esphome/packages/`.
- `name` is what people see and becomes the entity ID. `id` is in `snake_case`.
- Give the unit in a comment or in `unit_of_measurement`.
- Only the trap sequence may switch the relay, and the relay stays off at boot.

```yaml
switch:
  - platform: gpio
    pin: ${relay_pin}
    # Internal: only the trap sequence may switch it, so arming can't be
    # bypassed from Home Assistant or the web page.
    internal: true
    id: vacuum_relay
```

## OpenSCAD

- Names are in `snake_case` and sizes in millimeters.
- Shared sizes go in `trap_modules.scad`. That file and `helpers.scad` only define things and draw nothing.
- Each part is one closed solid that rests on `z = 0` and prints without supports.
- Write down where a size comes from: a drawing, a measurement or a guess.

```openscad
// ShopVac Rat Trap - Part Name
// What this part does

include <trap_modules.scad>

body_length = 125;  // Fits a 220mm bed (mm)

module part_name() {
    // ...
}

part_name();
```

## Documentation

- Short sentences and everyday words. Explain a technical term the first time.
- Say what is untested or estimated.
- Use relative links between pages: `[Parts](../hardware/bom.md)`.
- Home Assistant examples use the current syntax: `triggers`, `conditions`, `actions`.

## Commits

```
fix(firmware): keep the trap disarmed after a power cut

Say what changed and why. Wrap at 72 characters.

Fixes #123
```

Types: `feat`, `fix`, `docs`, `refactor`, `test`, `ci`, `chore`. Add `!` for a change that breaks existing traps, such as `feat!:`.
