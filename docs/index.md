# ShopVac Rat Trap

A printed tube trap that switches on a shop vacuum when two sensors agree a rodent is inside. It is one unit with one power cord: every part plugs in or clicks in.

![The assembled trap with the Atom Socket in its cradle](images/assembly.png)

!!! warning "Not tried on hardware yet"
    The firmware compiles and the 3D models pass their checks, but nobody has printed or run this design.

- **One vendor, one plug type**: M5Stack parts with Grove cables, about $68
- **No soldering, no mains wiring**: the vacuum plugs into a ready-made switched outlet on the trap
- **Two-signal detection**: distance and body heat must both agree
- **Display on the trap**: status, what to do next and how many it caught, without a phone
- **Works offline**: WiFi and [Home Assistant](software/home-assistant.md) are optional

<div class="grid cards" markdown>

-   :material-shield-alert:{ .lg .middle } **[Safety](getting-started/safety.md)**

    Read this first. It decides which vacuum you can use.

-   :material-rocket-launch:{ .lg .middle } **[Quick Start](getting-started/quick-start.md)**

    From parts to a working trap in five steps.

-   :material-cart:{ .lg .middle } **[Parts](hardware/bom.md)**

    One order of M5Stack parts plus the power cord.

-   :material-screwdriver:{ .lg .middle } **[Assembly](hardware/assembly.md)**

    No tools needed.

-   :material-home-assistant:{ .lg .middle } **[Home Assistant](software/home-assistant.md)**

    Alerts, dashboard and settings.

-   :material-lifebuoy:{ .lg .middle } **[Troubleshooting](reference/troubleshooting.md)**

    What the light means and what to do.

</div>

Questions, or something missing? [Open an issue](https://github.com/bandwith/ShopVacRatTrap/issues/new).
