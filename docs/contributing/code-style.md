---
title: Code Style
---

[prek](https://prek.j178.dev) formats and checks files when you commit. This page describes what prek cannot check. If you are not sure, copy the style of the code around your change.

## Everywhere

- Delete code that nothing uses.
- Write comments that say **why**, not what.
- Keep one source for each fact, and link to it.

## Python

- `ruff` formats and lints the code. A line has a maximum of 100 characters.
- Use type hints.
- Write a docstring if the name does not explain the function.
- Use the standard library instead of a new package, if you can.

## ESPHome

- Indent with two spaces.
- The main files are in `esphome/`. The shared parts are in `esphome/packages/`.
- `name` is the text that people see, and it becomes the entity ID. Write `id` in `snake_case`.
- Give the unit in a comment or in `unit_of_measurement`.
- Only the trap sequence can switch the relay. The relay stays off at boot.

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

- Write names in `snake_case` and sizes in millimeters.
- Put shared sizes in `trap_modules.scad`. That file and `helpers.scad` contain only definitions and draw nothing.
- Make each part one closed solid that rests on `z = 0` and prints without supports.
- Write down where a size comes from: a drawing, a measurement, or a guess.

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

The guides follow the main rules of [Simplified Technical English](https://www.asd-ste100.org/):

- Use one word for one action or thing, every time. The [Glossary](../reference/glossary.md) lists the terms.
- Use the active voice and simple tenses.
- Put one idea or one instruction in each sentence. Use 20 words or fewer for an instruction, and 25 or fewer for a description.
- Use a numbered list for three or more steps.
- Start a safety instruction with the command.
- Explain a technical term the first time you use it.
- Say what is untested or estimated.

Also follow these project rules:

- Use relative links between pages: `[Parts](../hardware/bom.md)`.
- Use a link name that makes sense without the text around it. Do not write "here" or "this page".
- Describe each picture in its alternative text. Put the information of a diagram in the text or a table too.
- Do not use color alone to give information.
- Write a warning as `:::danger[Title]`, with `:::` on the last line. You can also use `caution`, `note`, and `tip`.
- Use the current syntax in Home Assistant examples: `triggers`, `conditions`, `actions`.

## Commits

```
fix(firmware): keep the trap disarmed after a power cut

Say what changed and why. Wrap at 72 characters.

Fixes #123
```

Use one of these types: `feat`, `fix`, `docs`, `refactor`, `test`, `ci`, `chore`. Add `!` for a change that breaks existing traps, such as `feat!:`.
