---
title: Home Assistant
---

Home Assistant is optional. It adds alerts, a dashboard, and history.

## Connect the trap

1. Connect the trap and Home Assistant to the same network.
2. Open **Settings → Devices & services**. The trap appears there by itself.
3. Select **Add** and enter the `api_encryption_key` from your `secrets.yaml`.

If the trap does not appear, add the **ESPHome** integration yourself. Enter the IP address of the trap.

You need the ESPHome Device Builder app only if you want to change the firmware from Home Assistant. Older versions of Home Assistant call an app an add-on.

## Entities

### Sensors

| Entity ID | Description | Unit |
|-----------|-------------|------|
| `sensor.rat_trap_tof_distance` | Distance that the ToF sensor measures | mm |
| `sensor.rat_trap_vacuum_power` | Power of the vacuum | W |
| `sensor.rat_trap_vacuum_current` | Current of the vacuum | A |
| `sensor.rat_trap_mains_voltage` | Mains voltage | V |
| `sensor.rat_trap_last_fault` | Last fault, or "none" | text |
| `sensor.rat_trap_fault_count` | Faults since the first start | count |
| `sensor.rat_trap_total_catches` | Captures since the first start. This value never goes back to 0 | count |
| `sensor.rat_trap_total_visits` | How often something entered the armed trap. Your own hand counts too | count |
| `sensor.rat_trap_wifi_signal_strength` | WiFi signal strength | dBm |
| `sensor.rat_trap_total_vacuum_runtime` | Total run time of the vacuum | minutes |
| `binary_sensor.rat_trap_rodent_detected` | Both signals agree | |
| `binary_sensor.rat_trap_trap_triggered` | The vacuum is on | |
| `binary_sensor.rat_trap_ir_presence` | The TMOS PIR sensor detects body heat | |
| `binary_sensor.rat_trap_tube_occupied` | At least one of the two sensors detects something | |
| `binary_sensor.rat_trap_vacuum_overload` | The vacuum draws more than 1000W | |
| `binary_sensor.rat_trap_relay_stuck` | The vacuum draws power while the relay is off | |
| `binary_sensor.rat_trap_sensor_problem` | A sensor or the power meter does not answer | |

### Controls

| Entity ID | Description | Range |
|-----------|-------------|-------|
| `switch.rat_trap_system_armed` | Arms the trap, or stops the vacuum and disarms the trap | |
| `switch.rat_trap_manual_trigger` | Starts the vacuum immediately, if the trap is armed | |
| `number.rat_trap_capture_count` | Captures since you last set it to 0. [Sensor Logic](../hardware/sensor-logic.md#what-happens-during-a-run) explains when a run counts | 0-10000 |
| `number.rat_trap_detection_far_bound` | Longest distance that counts as a rodent | 30-60 mm |
| `number.rat_trap_vacuum_runtime` | How long the vacuum runs | 1-30 s |
| `number.rat_trap_cooldown_period` | Shortest time between the starts of two runs | 10-300 s |
| `button.rat_trap_run_diagnostics` | Looks for sensors that do not answer | |
| `button.rat_trap_restart` | Restarts the controller | |

## Alerts

The **Rat Trap Alerts** integration sends messages to your phone. It only reads the entities above. It never arms the trap and never starts the vacuum. It needs Home Assistant 2026.12 or newer.

### Install

1. Open the **Marketplace** in Home Assistant.
2. Open the three-dot menu and select **Custom repositories**.
3. Add `https://github.com/bandwith/ShopVacRatTrap` with the type **Integration**.
4. Download **Rat Trap Alerts**. Restart Home Assistant if it asks you to.
5. Open **Settings → Devices & services → Add integration** and search for **Rat Trap Alerts**.
6. Select your trap, your phone, and the alerts you want.

To change your selection later, select the gear icon of the integration. For a second trap, add the integration again.

To install the integration without the Marketplace:

1. Copy `custom_components/rat_trap` from this repository to the folder `custom_components` next to your `configuration.yaml`.
2. Restart Home Assistant.
3. Do steps 5 and 6 above.

### What it sends

| Alert | When |
|-------|------|
| Caught | A run ended and the trap counted a capture |
| Fault | The trap reports a fault, such as a stuck relay, an overload, or a tube that is not clear |
| Offline | Home Assistant has no contact with the trap for 10 minutes. This also happens when you turn off the cord switch |
| Empty the canister | Every morning at 8:00, until you set **Capture Count** to 0. A dead rodent smells within days |
| Visited but not caught | Something entered the armed trap, but the vacuum did not run. If this happens often, [set the far bound](../hardware/sensor-logic.md#set-the-far-bound) again |
| Check the bait | Nothing entered the tube for 14 days |
| Maintenance | The first day of each month. Follow the [schedule](../hardware/assembly.md#maintenance) |

If the trap or Home Assistant is offline during a capture or a fault, you get the message when both are online again.

:::danger[Turn off the cord switch immediately if the relay is stuck]
No other control can stop the vacuum in this case.
:::

:::danger[Never arm the trap from an automation]
The trap disarms itself after a fault. Read **Last Fault** and look into the tube before you arm the trap again.
:::

## Dashboard

The dashboard shows the same information as the display on the trap: the status and your next step. You can open it on a phone, or keep it open on an old tablet.

1. Add a **Manual** card to a dashboard.
2. Paste the text below. It uses only cards that Home Assistant includes.

**Stop** stops the vacuum and disarms the trap. The dashboard has no button to arm the trap, because someone may have a hand in the tube. Arm the trap with the button on the Atom Lite.

:::caution[The dashboard is not an emergency stop]
The dashboard needs WiFi. It can take a few minutes to show that the trap is offline. In an emergency, turn off the cord switch.
:::

```yaml
type: vertical-stack
cards:
  - type: heading
    heading: Rat trap
    icon: mdi:rodent
  - type: markdown
    content: |
      {% set armed = states('switch.rat_trap_system_armed') %}
      {% set fault = states('sensor.rat_trap_last_fault') %}
      {% set caught = states('number.rat_trap_capture_count') | int(0) %}
      {% if armed not in ['on', 'off'] %}
      ## ⚫ No contact

      Check the power and WiFi. The trap may still be armed.
      {% elif is_state('binary_sensor.rat_trap_relay_stuck', 'on') %}
      ## 🟡 Relay stuck

      Switch the trap off at the cord **now**.
      {% elif is_state('binary_sensor.rat_trap_trap_triggered', 'on') %}
      ## 🔴 Vacuum running

      Keep your hands away.
      {% elif is_state('binary_sensor.rat_trap_sensor_problem', 'on') %}
      ## 🟡 Fault

      {{ fault }}. Switch the trap off at the cord and check the plugs.
      {% elif armed == 'off' and fault != 'none' %}
      ## 🔵 Stopped by a fault

      {{ fault }}. Switch the trap off at the cord and check the tube. Then arm it at the trap.
      {% elif armed == 'off' %}
      ## 🔵 Disarmed

      Press the button on the trap to arm it.
      {% elif caught > 0 %}
      ## 🟢 Armed, {{ caught }} caught

      Empty the canister, then set **Caught** to 0.
      {% else %}
      ## 🟢 Armed

      Nothing to do.
      {% endif %}
  - type: button
    name: Stop
    icon: mdi:stop-circle
    show_state: false
    tap_action:
      action: perform-action
      perform_action: switch.turn_off
      target:
        entity_id: switch.rat_trap_system_armed
  - type: grid
    columns: 2
    square: false
    cards:
      - type: tile
        entity: number.rat_trap_capture_count
        name: Caught
      - type: tile
        entity: binary_sensor.rat_trap_tube_occupied
        name: Tube
      - type: tile
        entity: sensor.rat_trap_total_catches
        name: Caught in all
      - type: tile
        entity: sensor.rat_trap_total_visits
        name: Visits in all
  - type: history-graph
    hours_to_show: 24
    entities:
      - entity: binary_sensor.rat_trap_trap_triggered
        name: Vacuum
      - entity: sensor.rat_trap_tof_distance
        name: Distance
```

## Problems

Read [Troubleshooting](../reference/troubleshooting.md#wifi-and-home-assistant).
