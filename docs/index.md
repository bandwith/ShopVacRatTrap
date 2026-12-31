# ShopVac Rat Trap

This trap is a printed tube with two sensors and a shop vacuum. When both sensors detect a rodent, the trap starts the vacuum. The trap is one unit with one power cord. All parts plug in or click in.

![The assembled trap with the Atom Socket in its cradle](images/assembly.png)

!!! warning "Nobody tried this design on hardware yet"
    The firmware compiles, and the 3D models pass their checks. Nobody printed or ran the trap.

- **One vendor, one plug type**: M5Stack parts with Grove cables, about $68
- **No soldering, no mains wiring**: the vacuum plugs into a finished, switched outlet on the trap
- **Two signals**: distance and body heat must agree
- **Display on the trap**: shows the status, your next step, and the number of captures, without a phone
- **Works offline**: WiFi and [Home Assistant](software/home-assistant.md) are optional

<div class="grid cards" markdown>

-   :material-shield-alert:{ .lg .middle } **[Safety](getting-started/safety.md)**

    Read this page first. It tells you which vacuum you can use.

-   :material-rocket-launch:{ .lg .middle } **[Quick Start](getting-started/quick-start.md)**

    Go from the parts to a working trap in five steps.

-   :material-cart:{ .lg .middle } **[Parts](hardware/bom.md)**

    Order the M5Stack parts and the power cord.

-   :material-screwdriver:{ .lg .middle } **[Assembly](hardware/assembly.md)**

    Build the trap without tools.

-   :material-home-assistant:{ .lg .middle } **[Home Assistant](software/home-assistant.md)**

    Add alerts, a dashboard, and settings.

-   :material-lifebuoy:{ .lg .middle } **[Troubleshooting](reference/troubleshooting.md)**

    Learn what the light means and what to do.

</div>

If you have a question or something is missing, [open an issue](https://github.com/bandwith/ShopVacRatTrap/issues/new).
