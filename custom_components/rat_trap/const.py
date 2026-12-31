"""Names shared by the alerts and the setup form."""

DOMAIN = "rat_trap"
CONF_ALERTS = "alerts"
CONF_TARGETS = "targets"

ALERTS = ["caught", "fault", "offline", "empty", "visited", "bait", "maintenance"]

# The trap's entities by the names in its firmware. They stay the same when somebody renames
# an entity in Home Assistant.
ARMED = ("switch", "System Armed")
CAUGHT = ("number", "Capture Count")
FAULT = ("sensor", "Last Fault")
FAULTS = ("sensor", "Fault Count")
OCCUPIED = ("binary_sensor", "Tube Occupied")
VACUUM = ("binary_sensor", "Trap Triggered")
ENTITIES = {ARMED, CAUGHT, FAULT, FAULTS, OCCUPIED, VACUUM}
