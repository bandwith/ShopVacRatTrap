# Home Assistant Integration

Complete guide for integrating your ShopVac Rat Trap with Home Assistant.

## Automatic Discovery

ESPHome devices are automatically discovered in Home Assistant when on the same network.

### Initial Setup

1. **ESPHome Add-on** (Recommended)
   - Navigate to **Settings → Add-ons → Add-on Store**
   - Install "ESPHome"
   - Click "Open Web UI"

2. **Add Device**
   - Devices automatically appear in **Settings → Integrations**
   - Click "Configure" on the discovered trap
   - Enter API encryption key from `secrets.yaml`

## Available Entities

### Sensors

| Entity ID | Description | Unit |
|-----------|-------------|------|
| `sensor.rat_trap_tof_distance` | Distance measurement | mm |
| `sensor.rat_trap_vacuum_power` | Vacuum power | W |
| `sensor.rat_trap_vacuum_current` | Vacuum current | A |
| `sensor.rat_trap_mains_voltage` | Mains voltage | V |
| `sensor.rat_trap_last_fault` | Last fault, or "none" | text |
| `sensor.rat_trap_fault_count` | Faults since first start | count |
| `number.rat_trap_capture_count` | Captures since you last set it to 0. Counts a run when the vacuum ran and the tube was clear afterwards | count |
| `sensor.rat_trap_wifi_signal_strength` | Signal strength | dBm |
| `sensor.rat_trap_total_vacuum_runtime` | Total runtime | minutes |

### Binary Sensors

| Entity ID | Description |
|-----------|-------------|
| `binary_sensor.rat_trap_rodent_detected` | All three signals agree right now |
| `binary_sensor.rat_trap_trap_triggered` | Vacuum active |
| `binary_sensor.rat_trap_ir_presence` | Body heat detected |
| `binary_sensor.rat_trap_tube_occupied` | Distance or body heat sees something |
| `binary_sensor.rat_trap_vacuum_overload` | Vacuum draws more than 1000W |
| `binary_sensor.rat_trap_relay_stuck` | Power flows with the relay off |

### Controls (Numbers)

| Entity ID | Description | Range |
|-----------|-------------|-------|
| `number.rat_trap_detection_near_bound` | ToF window start | 10-200mm |
| `number.rat_trap_detection_far_bound` | ToF window end | 50-1000mm |
| `number.rat_trap_vibration_threshold` | Vibration sensitivity | 10-30 m/s² |
| `number.rat_trap_vacuum_runtime` | Vacuum duration | 1-30s |
| `number.rat_trap_cooldown_period` | Retrigger delay | 10-300s |

### Switches

| Entity ID | Description |
|-----------|-------------|
| `switch.rat_trap_system_armed` | Arm/disarm trap |
| `switch.rat_trap_manual_trigger` | Manual vacuum test |

### Buttons

| Entity ID | Description |
|-----------|-------------|
| `button.rat_trap_restart` | Restart controller |
| `button.rat_trap_run_diagnostics` | System health check |

## Dashboard Example

### Card Configuration

```yaml
type: vertical-stack
cards:
  # Status Card
  - type: entities
    title: Rat Trap Status
    entities:
      - entity: switch.rat_trap_system_armed
        name: System Armed
      - entity: binary_sensor.rat_trap_rodent_detected
        name: Rodent Detected
      - entity: sensor.rat_trap_last_fault
        name: Last Fault
      - entity: number.rat_trap_capture_count
        name: Total Captures

  # Sensor Readings
  - type: entities
    title: Sensor Readings
    entities:
      - entity: sensor.rat_trap_tof_distance
        name: Distance
      - entity: binary_sensor.rat_trap_ir_presence
        name: Body Heat

  # System Health
  - type: entities
    title: System Health
    entities:
      - entity: sensor.rat_trap_vacuum_power
        name: Vacuum Power
      - entity: sensor.rat_trap_wifi_signal_strength
        name: WiFi Signal
      - entity: sensor.rat_trap_total_vacuum_runtime
        name: Vacuum Runtime

  # Controls
  - type: entities
    title: Configuration
    entities:
      - entity: number.rat_trap_detection_near_bound
      - entity: number.rat_trap_detection_far_bound
      - entity: number.rat_trap_vacuum_runtime
      - entity: number.rat_trap_cooldown_period
```

## Automations

### Basic Capture Notification

```yaml
automation:
  - alias: "Rat Trap - Capture Alert"
    description: "Notify when rodent is captured"
    trigger:
      - platform: state
        entity_id: number.rat_trap_capture_count
        not_from: ["unavailable", "unknown"]
        not_to: ["unavailable", "unknown"]
    condition:
      - condition: template
        value_template: "{{ trigger.to_state.state | int > trigger.from_state.state | int }}"
    action:
      - service: notify.mobile_app_your_phone
        data:
          title: "🐀 Rat Trap Alert"
          message: "Rodent captured at {{ now().strftime('%I:%M %p') }}"
          data:
            tag: rat_trap
            importance: high
            channel: Alerts
```

For a picture with the alert, see the [optional camera](../hardware/camera.md).

### Fault Alert

Sent for every fault: stuck relay, overload, vacuum did not start, tube not clear. A stuck relay needs you at once: only the switch on the power cord stops the vacuum.

```yaml
automation:
  - alias: "Rat Trap - Fault Alert"
    trigger:
      - platform: state
        entity_id: sensor.rat_trap_fault_count
        not_from: ["unavailable", "unknown"]
        not_to: ["unavailable", "unknown"]
    action:
      - service: notify.mobile_app_your_phone
        data:
          title: "⚠️ Rat Trap Fault"
          message: "{{ states('sensor.rat_trap_last_fault') }}. Switch the trap off at the cord before you touch it."
          data:
            tag: rat_trap_fault
            importance: high
```

### Nightly Disarm

```yaml
automation:
  - alias: "Rat Trap - Auto Disarm at Night"
    description: "Disarm trap during sleep hours"
    trigger:
      - platform: time
        at: "23:00:00"
    action:
      - service: switch.turn_off
        target:
          entity_id: switch.rat_trap_system_armed
      - service: notify.mobile_app_your_phone
        data:
          message: "Rat trap disarmed for the night"
```

### Morning Re-arm

```yaml
automation:
  - alias: "Rat Trap - Auto Arm in Morning"
    description: "Rearm trap in the morning"
    trigger:
      - platform: time
        at: "06:00:00"
    action:
      - service: switch.turn_on
        target:
          entity_id: switch.rat_trap_system_armed
      - service: notify.mobile_app_your_phone
        data:
          message: "Rat trap armed for the day"
```

### Empty the Canister

A caught rodent starts to smell and rot within days. This reminds you every morning until you empty the canister and set **Capture Count** back to 0.

```yaml
automation:
  - alias: "Rat Trap - Empty Canister"
    trigger:
      - platform: time
        at: "08:00:00"
    condition:
      - condition: numeric_state
        entity_id: number.rat_trap_capture_count
        above: 0
    action:
      - service: notify.mobile_app_your_phone
        data:
          title: "Empty the rat trap"
          message: "{{ states('number.rat_trap_capture_count') | int }} capture(s) in the canister. Empty it and set Capture Count to 0."
          data:
            tag: rat_trap_empty
```

### Maintenance Reminder

```yaml
automation:
  - alias: "Rat Trap - Monthly Maintenance Reminder"
    description: "Remind to clean sensors"
    trigger:
      - platform: time
        at: "09:00:00"
    condition:
      - condition: template
        value_template: "{{ now().day == 1 }}"
    action:
      - service: notify.mobile_app_your_phone
        data:
          title: "🔧 Rat Trap Maintenance"
          message: "Time for monthly sensor cleaning and inspection"
```

## Advanced Features

### Statistics Tracking

```yaml
# configuration.yaml
sensor:
  - platform: history_stats
    name: "Trap Triggers Today"
    entity_id: binary_sensor.rat_trap_trap_triggered
    state: "on"
    type: count
    start: "{{ now().replace(hour=0, minute=0, second=0) }}"
    end: "{{ now() }}"

  - platform: history_stats
    name: "Trap Armed Time Today"
    entity_id: switch.rat_trap_system_armed
    state: "on"
    type: time
    start: "{{ now().replace(hour=0, minute=0, second=0) }}"
    end: "{{ now() }}"
```

### Persistent Notifications

```yaml
automation:
  - alias: "Rat Trap - Persistent Capture Notification"
    trigger:
      - platform: state
        entity_id: number.rat_trap_capture_count
        not_from: ["unavailable", "unknown"]
        not_to: ["unavailable", "unknown"]
    condition:
      - condition: template
        value_template: "{{ trigger.to_state.state | int > trigger.from_state.state | int }}"
    action:
      - service: persistent_notification.create
        data:
          title: "Rat Trap Alert"
          message: "Rodent captured at {{ now().strftime('%I:%M %p on %B %d') }}"
          notification_id: "rat_trap_{{ now().timestamp() }}"
```

## Lovelace Custom Cards

### Mini Graph Card

```yaml
type: custom:mini-graph-card
entities:
  - sensor.rat_trap_tof_distance
name: Distance Sensor
hours_to_show: 24
points_per_hour: 4
line_width: 2
show:
  labels: true
  points: false
```

### Button Card

```yaml
type: custom:button-card
entity: switch.rat_trap_manual_trigger
name: Test Vacuum
icon: mdi:play-circle
tap_action:
  action: toggle
styles:
  card:
    - font-size: 16px
    - height: 100px
  icon:
    - width: 50px
```

## Node-RED Integration

Example flow for advanced automations:

```json
[
  {
    "id": "capture_flow",
    "type": "server-state-changed",
    "name": "Rodent Captured",
    "server": "home_assistant",
    "entityid": "number.rat_trap_capture_count"
  }
]
```

## Troubleshooting

### Device Not Discovered

1. Check same network/VLAN
2. Verify mDNS enabled
3. Manually add integration with IP

### Entities Not Updating

1. Check ESPHome logs
2. Verify API connection
3. Restart Home Assistant integration

### Automations Not Triggering

1. Check automation conditions
2. Verify entity IDs are correct
3. Test in Developer Tools

## Related Documentation

- [ESPHome Configuration](esphome-config.md)
- [Installation Guide](installation.md)
- [Troubleshooting](../reference/troubleshooting.md)

---

**Need Help?** Join the [Home Assistant Community](https://community.home-assistant.io)
