"""Alerts for the ShopVac Rat Trap. It only reads the trap's entities and never controls it."""

from datetime import datetime, timedelta

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_DEVICE_ID, STATE_OFF, STATE_ON, STATE_UNAVAILABLE
from homeassistant.core import CALLBACK_TYPE, Event, HomeAssistant, State, callback
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.event import (
    async_call_later,
    async_track_entity_registry_updated_event,
    async_track_state_change_event,
    async_track_time_change,
)
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from .const import (
    ARMED,
    CAUGHT,
    CONF_ALERTS,
    CONF_TARGETS,
    DOMAIN,
    ENTITIES,
    FAULT,
    FAULTS,
    OCCUPIED,
    VACUUM,
)

type RatTrapConfigEntry = ConfigEntry[Alerts]

OFFLINE_AFTER = timedelta(minutes=10)
FAULT_TEXT_DELAY = timedelta(seconds=2)
VISIT_ENDS_AFTER = timedelta(minutes=1)
# Longer than the trap's shortest time between two runs
AFTER_RUN = timedelta(minutes=2)
BAIT_AFTER = timedelta(days=14)


def find_entities(hass: HomeAssistant, device_id: str) -> dict[tuple[str, str], str]:
    """Return the entity IDs of the trap's entities that this device has."""
    return {
        key: entity.entity_id
        for entity in er.async_entries_for_device(er.async_get(hass), device_id)
        if entity.platform == "esphome"
        and (key := (entity.domain, entity.original_name)) in ENTITIES
    }


def _store(hass: HomeAssistant, entry: ConfigEntry) -> Store[dict[str, int | str]]:
    return Store(hass, 1, f"{DOMAIN}.{entry.entry_id}")


async def async_setup_entry(hass: HomeAssistant, entry: RatTrapConfigEntry) -> None:
    """Start the alerts of one trap."""
    entities = find_entities(hass, entry.data[CONF_DEVICE_ID])
    if entities.keys() != ENTITIES:
        raise ConfigEntryNotReady(translation_domain=DOMAIN, translation_key="trap_missing")
    entry.runtime_data = Alerts(hass, entry, entities)
    await entry.runtime_data.async_start()


async def async_unload_entry(hass: HomeAssistant, entry: RatTrapConfigEntry) -> None:
    """Stop the alerts. Everything else is stopped by async_on_unload."""
    await entry.runtime_data.async_save()


async def async_remove_entry(hass: HomeAssistant, entry: RatTrapConfigEntry) -> None:
    """Delete what was remembered."""
    await _store(hass, entry).async_remove()


class Alerts:
    """Watch one trap and send messages."""

    def __init__(
        self, hass: HomeAssistant, entry: RatTrapConfigEntry, entities: dict[tuple[str, str], str]
    ) -> None:
        self.hass = hass
        self.entry = entry
        self.entities = entities
        self.store = _store(hass, entry)
        # Kept over restarts, so that nothing is missed or sent twice: the last counts and visit
        self.seen: dict[str, int | str] = {}
        self.timers: dict[str, CALLBACK_TYPE] = {}

    async def async_start(self) -> None:
        """Load what was seen before and start to watch."""
        self.seen = await self.store.async_load() or {"visit": dt_util.utcnow().isoformat()}
        for key, action in (
            (CAUGHT, self._count_changed),
            (FAULTS, self._count_changed),
            (ARMED, self._contact_changed),
            (OCCUPIED, self._occupied_changed),
        ):
            self.entry.async_on_unload(
                async_track_state_change_event(self.hass, self.entities[key], action)
            )
        self.entry.async_on_unload(
            async_track_entity_registry_updated_event(
                self.hass, list(self.entities.values()), self._registry_changed
            )
        )
        self.entry.async_on_unload(
            async_track_time_change(self.hass, self._every_morning, hour=8, minute=0, second=0)
        )
        self.entry.async_on_unload(self._stop_timers)
        self._check_counts()
        self._check_contact()

    async def async_save(self) -> None:
        """Save now."""
        await self.store.async_save(self.seen)

    @callback
    def _send(self, alert: str, title: str, message: str) -> None:
        if alert in self.entry.options[CONF_ALERTS]:
            self.hass.async_create_task(
                self.hass.services.async_call(
                    "notify",
                    "send_message",
                    {
                        "entity_id": self.entry.options[CONF_TARGETS],
                        "title": f"{self.entry.title}: {title}",
                        "message": message,
                    },
                )
            )

    @callback
    def _state(self, key: tuple[str, str]) -> str:
        state = self.hass.states.get(self.entities[key])
        return state.state if state else STATE_UNAVAILABLE

    @callback
    def _count(self, key: tuple[str, str]) -> int | None:
        try:
            return int(float(self._state(key)))
        except ValueError:
            return None

    @callback
    def _start_timer(self, name: str, delay: timedelta, action: CALLBACK_TYPE) -> None:
        self._stop_timer(name)

        @callback
        def done(_now: datetime) -> None:
            del self.timers[name]
            action()

        self.timers[name] = async_call_later(self.hass, delay, done)

    @callback
    def _stop_timer(self, name: str) -> None:
        if cancel := self.timers.pop(name, None):
            cancel()

    @callback
    def _stop_timers(self) -> None:
        for name in list(self.timers):
            self._stop_timer(name)

    @callback
    def _registry_changed(self, event: Event[er.EventEntityRegistryUpdatedData]) -> None:
        if event.data["action"] == "remove" or "entity_id" in event.data.get("changes", {}):
            self.hass.config_entries.async_schedule_reload(self.entry.entry_id)

    @callback
    def _count_changed(self, _event: Event) -> None:
        self._check_counts()

    @callback
    def _check_counts(self) -> None:
        for key, action in ((CAUGHT, self._caught), (FAULTS, self._fault)):
            count = self._count(key)
            if count is None or count == (before := self.seen.get(key[1])):
                continue
            self.seen[key[1]] = count
            self.store.async_delay_save(lambda: self.seen, 1)
            if before is not None and count > before:
                action()

    @callback
    def _caught(self) -> None:
        self._send("caught", "caught", f"{self._count(CAUGHT)} caught since it was last emptied.")

    @callback
    def _fault(self) -> None:
        # After an outage the count can arrive before the text
        self._start_timer("fault", FAULT_TEXT_DELAY, self._send_fault)

    @callback
    def _send_fault(self) -> None:
        text = self._state(FAULT)
        if text in ("none", STATE_UNAVAILABLE, "unknown"):
            text = "The trap reported a fault"
        self._send(
            "fault", "fault", f"{text}. Switch the trap off at the cord before you touch it."
        )

    @callback
    def _contact_changed(self, _event: Event) -> None:
        self._check_contact()

    @callback
    def _check_contact(self) -> None:
        if self._state(ARMED) != STATE_UNAVAILABLE:
            self._stop_timer("offline")
        elif "offline" not in self.timers:
            self._start_timer("offline", OFFLINE_AFTER, self._offline)

    @callback
    def _offline(self) -> None:
        self._send("offline", "offline", "No contact for 10 minutes. Check the power and WiFi.")

    @callback
    def _occupied_changed(self, event: Event) -> None:
        old: State | None = event.data["old_state"]
        new: State | None = event.data["new_state"]
        self._stop_timer("visit")
        if old is None or new is None:
            return
        if (old.state, new.state) == (STATE_OFF, STATE_ON):
            self.seen["visit"] = dt_util.utcnow().isoformat()
            self.store.async_delay_save(lambda: self.seen, 1)
        elif (old.state, new.state) == (STATE_ON, STATE_OFF):
            came = old.last_changed
            self._start_timer("visit", VISIT_ENDS_AFTER, lambda: self._visited(came))

    @callback
    def _visited(self, came: datetime) -> None:
        run = self.hass.states.get(self.entities[VACUUM])
        # A run during the visit gives a negative time
        if self._state(ARMED) == STATE_ON and run and came - run.last_changed > AFTER_RUN:
            self._send("visited", "visited", "Something was in the tube but was not caught.")

    @callback
    def _every_morning(self, now: datetime) -> None:
        if (caught := self._count(CAUGHT)) and caught > 0:
            self._send(
                "empty",
                "empty the canister",
                f"{caught} caught. Empty the canister and set Capture Count to 0.",
            )
        visit = dt_util.parse_datetime(str(self.seen["visit"]))
        if visit is None or dt_util.utcnow() - visit >= BAIT_AFTER:
            self.seen["visit"] = dt_util.utcnow().isoformat()
            self.store.async_delay_save(lambda: self.seen, 1)
            self._send("bait", "check the bait", "Nothing has entered the trap for 14 days.")
        if now.day == 1:
            self._send(
                "maintenance", "maintenance", "Clean the sensor windows and check the plugs."
            )
