# Home Assistant

Home Assistant is optional. It adds alerts, a dashboard and history.

## Connect the trap

1. Open **Settings → Devices & services**. The trap appears there by itself when it is on the same network.
2. Select **Add** and enter the `api_encryption_key` from your `secrets.yaml`.

If it does not appear, add the **ESPHome** integration by hand with the trap's IP address. You do not need the ESPHome Device Builder app (called an add-on in older versions) unless you want to change the firmware from Home Assistant.

## Entities

### Sensors

| Entity ID | Description | Unit |
|-----------|-------------|------|
| `sensor.rat_trap_tof_distance` | Distance measurement | mm |
| `sensor.rat_trap_vacuum_power` | Vacuum power | W |
| `sensor.rat_trap_vacuum_current` | Vacuum current | A |
| `sensor.rat_trap_mains_voltage` | Mains voltage | V |
| `sensor.rat_trap_last_fault` | Last fault, or "none" | text |
| `sensor.rat_trap_fault_count` | Faults since first start | count |
| `sensor.rat_trap_total_catches` | Captures since first start. Never goes back to 0 | count |
| `sensor.rat_trap_total_visits` | Times something entered the armed trap. Your own hand counts too | count |
| `sensor.rat_trap_wifi_signal_strength` | Signal strength | dBm |
| `sensor.rat_trap_total_vacuum_runtime` | Total runtime | minutes |
| `binary_sensor.rat_trap_rodent_detected` | Both signals agree | |
| `binary_sensor.rat_trap_trap_triggered` | Vacuum active | |
| `binary_sensor.rat_trap_ir_presence` | Body heat detected | |
| `binary_sensor.rat_trap_tube_occupied` | Distance or body heat sees something | |
| `binary_sensor.rat_trap_vacuum_overload` | Vacuum draws more than 1000W | |
| `binary_sensor.rat_trap_relay_stuck` | Power flows with the relay off | |
| `binary_sensor.rat_trap_sensor_problem` | A sensor or the power meter does not answer | |

### Controls

| Entity ID | Description | Range |
|-----------|-------------|-------|
| `switch.rat_trap_system_armed` | Arm the trap, or stop and disarm it | |
| `switch.rat_trap_manual_trigger` | Run the vacuum now, if the trap is armed | |
| `number.rat_trap_capture_count` | Captures since you last set it to 0. Counts a run when the power meter shows that the vacuum ran, the sensors kept answering and the tube was clear afterwards | 0-10000 |
| `number.rat_trap_detection_far_bound` | Farthest distance that counts | 30-60 mm |
| `number.rat_trap_vacuum_runtime` | How long the vacuum runs | 1-30 s |
| `number.rat_trap_cooldown_period` | Shortest time between two runs | 10-300 s |
| `button.rat_trap_run_diagnostics` | Look for sensors that do not answer | |
| `button.rat_trap_restart` | Restart the controller | |

## Alerts

The **Rat Trap Alerts** integration sends messages to your phone. It only reads the entities above and never arms or starts the trap. It needs Home Assistant 2026.12 or newer.

### Install

1. Open the **Marketplace** in Home Assistant. Open the three-dot menu and select **Custom repositories**.
2. Add `https://github.com/bandwith/ShopVacRatTrap` with the type **Integration**, then download **Rat Trap Alerts**. Restart Home Assistant if it asks you to.
3. Open **Settings → Devices & services → Add integration** and search for **Rat Trap Alerts**.
4. Select your trap, your phone and the alerts you want.

To change them later, select the gear icon of the integration. For a second trap, add the integration again.

To install it without the Marketplace, copy `custom_components/rat_trap` from this repository to the folder `custom_components` next to your `configuration.yaml`, and restart.

### What it sends

| Alert | When |
|-------|------|
| Caught | A run ended and the tube was clear |
| Fault | Every fault, such as a stuck relay, overload or a tube that is not clear |
| Offline | No contact for 10 minutes, also when you switch the trap off at the cord |
| Empty the canister | Every morning at 8:00, until you set **Capture Count** to 0. A caught rodent smells within days |
| Visited but not caught | Something was in the armed trap, but the vacuum did not run. If this happens often, check the [far bound](../hardware/sensor-logic.md#set-the-far-bound) |
| Check the bait | Nothing has entered the tube for 14 days |
| Maintenance | On the first day of each month. See the [schedule](../hardware/assembly.md#maintenance) |

Catches and faults that happen while the trap or Home Assistant is offline are sent when both are back.

!!! danger "A stuck relay needs you at once"
    Only the switch on the power cord stops the vacuum then.

!!! danger "Never arm the trap from an automation"
    The trap disarms itself after a fault. Read **Last Fault** and check the tube before you arm it again.

## Dashboard

It shows the same as the display on the trap. Open it on a phone, or leave it open on an old tablet where you will see it. It says what the trap is doing and what you should do next.

Add a **Manual** card to a dashboard and paste this. It only uses cards that come with Home Assistant. **Stop** disarms the trap and stops the vacuum. There is no button to arm it, because someone may have a hand in the tube: arm it at the trap.

!!! warning "The dashboard is not an emergency stop"
    It needs WiFi, and it can take a few minutes to notice that the trap is gone. Use the switch on the power cord.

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

See [Troubleshooting](../reference/troubleshooting.md#wifi-and-home-assistant).
