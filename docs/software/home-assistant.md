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

Sent for every fault: stuck relay, overload, vacuum did not start, tube not clear, restarted during a run, sensor not responding. It repeats when an offline trap returns with a fault. A stuck relay needs you at once: only the switch on the power cord stops the vacuum.

```yaml
alias: Rat Trap - Fault alert
triggers:
  - trigger: state
    entity_id: sensor.rat_trap_fault_count
    not_from: [unavailable, unknown]
    not_to: [unavailable, unknown]
  # A fault while the trap was offline
  - trigger: state
    entity_id: sensor.rat_trap_last_fault
    from: [unavailable, unknown]
    not_to: ["none", unavailable, unknown]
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

### Trap offline

A trap without power or WiFi looks the same as a quiet one. This tells you after 10 minutes. It also does so when you switch the trap off at the cord.

```yaml
alias: Rat Trap - Offline
triggers:
  - trigger: state
    entity_id: switch.rat_trap_system_armed
    to: unavailable
    for:
      minutes: 10
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Rat trap offline
      message: No contact for 10 minutes. Check the power and WiFi.
      data:
        tag: rat_trap_offline
```

### Visited but not caught

Something was in the tube, but the vacuum did not run. If this happens often, check the [far bound](../hardware/sensor-logic.md#set-the-far-bound). Visits within 2 minutes after a run are ignored, because the trap may still be in its cooldown.

```yaml
alias: Rat Trap - Visited but not caught
triggers:
  - trigger: state
    entity_id: binary_sensor.rat_trap_tube_occupied
    from: "on"
    to: "off"
    for:
      minutes: 1
conditions:
  - condition: state
    entity_id: switch.rat_trap_system_armed
    state: "on"
  - condition: template
    value_template: >-
      {{ trigger.from_state.last_changed
      - states.binary_sensor.rat_trap_trap_triggered.last_changed
      > timedelta(minutes=2) }}
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Rat trap
      message: "Something visited at {{ now().strftime('%H:%M') }} but was not caught."
      data:
        tag: rat_trap_visit
```

### Check the bait

Sent when nothing has entered the tube for 14 days, then every 14 days. The automation also runs on every visit without sending anything: that is how it remembers the last one, even after a restart. The 14 days start on the first morning.

```yaml
alias: Rat Trap - Check the bait
triggers:
  - trigger: state
    entity_id: binary_sensor.rat_trap_tube_occupied
    from: "off"
    to: "on"
    id: visit
  - trigger: time
    at: "08:00:00"
    id: morning
conditions:
  - condition: template
    value_template: >-
      {{ trigger.id == 'visit' or this.attributes.last_triggered is none
      or now() - this.attributes.last_triggered >= timedelta(days=14) }}
actions:
  - condition: template
    value_template: "{{ trigger.id == 'morning' and this.attributes.last_triggered is not none }}"
  - action: notify.mobile_app_your_phone
    data:
      title: Check the rat trap's bait
      message: Nothing has entered the trap for 14 days.
      data:
        tag: rat_trap_bait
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
