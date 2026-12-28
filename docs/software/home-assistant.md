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
| `sensor.rat_trap_wifi_signal_strength` | Signal strength | dBm |
| `sensor.rat_trap_total_vacuum_runtime` | Total runtime | minutes |
| `binary_sensor.rat_trap_rodent_detected` | All three signals agree right now | |
| `binary_sensor.rat_trap_trap_triggered` | Vacuum active | |
| `binary_sensor.rat_trap_ir_presence` | Body heat detected | |
| `binary_sensor.rat_trap_tube_occupied` | Distance or body heat sees something | |
| `binary_sensor.rat_trap_vacuum_overload` | Vacuum draws more than 1000W | |
| `binary_sensor.rat_trap_relay_stuck` | Power flows with the relay off | |

### Controls

| Entity ID | Description | Range |
|-----------|-------------|-------|
| `switch.rat_trap_system_armed` | Arm or disarm the trap | |
| `switch.rat_trap_manual_trigger` | Run the vacuum now, if the trap is armed | |
| `number.rat_trap_capture_count` | Captures since you last set it to 0. Counts a run when the vacuum ran and the tube was clear afterwards | 0-10000 |
| `number.rat_trap_detection_near_bound` | Nearest distance that counts | 10-200 mm |
| `number.rat_trap_detection_far_bound` | Farthest distance that counts | 50-1000 mm |
| `number.rat_trap_vibration_threshold` | Vibration needed. Higher is less sensitive | 10-30 m/s² |
| `number.rat_trap_vacuum_runtime` | How long the vacuum runs | 1-30 s |
| `number.rat_trap_cooldown_period` | Shortest time between two runs | 10-300 s |
| `button.rat_trap_run_diagnostics` | Look for sensors that do not answer | |
| `button.rat_trap_restart` | Restart the controller | |

## Automations

Create an automation, open the three-dot menu, select **Edit in YAML** and paste one of these. Replace `notify.mobile_app_your_phone` with your phone.

!!! danger "Never arm the trap from an automation"
    The trap disarms itself after a fault. Read **Last Fault** and check the tube before you arm it again.

### Capture alert

```yaml
alias: Rat Trap - Capture alert
triggers:
  - trigger: state
    entity_id: number.rat_trap_capture_count
    not_from: [unavailable, unknown]
    not_to: [unavailable, unknown]
conditions:
  - condition: template
    value_template: "{{ trigger.to_state.state | int > trigger.from_state.state | int }}"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Rat trap
      message: "Rodent caught at {{ now().strftime('%H:%M') }}"
      data:
        tag: rat_trap
```

For a picture with the alert, see the [optional camera](../hardware/camera.md).

### Fault alert

Sent for every fault: stuck relay, overload, vacuum did not start, tube not clear. A stuck relay needs you at once: only the switch on the power cord stops the vacuum.

```yaml
alias: Rat Trap - Fault alert
triggers:
  - trigger: state
    entity_id: sensor.rat_trap_fault_count
    not_from: [unavailable, unknown]
    not_to: [unavailable, unknown]
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Rat trap fault
      message: "{{ states('sensor.rat_trap_last_fault') }}. Switch the trap off at the cord before you touch it."
      data:
        tag: rat_trap_fault
```

### Empty the canister

A caught rodent starts to smell and rot within days. This reminds you every morning until you empty the canister and set **Capture Count** back to 0.

```yaml
alias: Rat Trap - Empty the canister
triggers:
  - trigger: time
    at: "08:00:00"
conditions:
  - condition: numeric_state
    entity_id: number.rat_trap_capture_count
    above: 0
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Empty the rat trap
      message: "{{ states('number.rat_trap_capture_count') | int }} caught. Empty the canister and set Capture Count to 0."
      data:
        tag: rat_trap_empty
```

### Monthly maintenance

```yaml
alias: Rat Trap - Monthly maintenance
triggers:
  - trigger: time
    at: "09:00:00"
conditions:
  - condition: template
    value_template: "{{ now().day == 1 }}"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Rat trap maintenance
      message: Clean the sensor windows and check the plugs.
```

The full schedule is in the [Assembly Guide](../hardware/assembly.md#maintenance).

## Dashboard

Add a **Manual** card to a dashboard and paste this. It only uses cards that come with Home Assistant.

```yaml
type: vertical-stack
cards:
  - type: heading
    heading: Rat trap
    icon: mdi:rodent
  - type: grid
    columns: 2
    square: false
    cards:
      - type: tile
        entity: switch.rat_trap_system_armed
        name: Armed
      - type: tile
        entity: number.rat_trap_capture_count
        name: Caught
      - type: tile
        entity: binary_sensor.rat_trap_tube_occupied
        name: Tube
      - type: tile
        entity: sensor.rat_trap_last_fault
        name: Last fault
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
