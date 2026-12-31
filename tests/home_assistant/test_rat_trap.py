"""Test the Home Assistant alerts. The command is in docs/contributing/development.md."""

from datetime import timedelta

import pytest

pytest.importorskip("pytest_homeassistant")

from homeassistant.config_entries import ConfigEntryState
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.util import dt as dt_util
from pytest_homeassistant.common import (
    MockConfigEntry,
    async_fire_time_changed,
    async_mock_service,
)

from custom_components.rat_trap.const import (
    ALERTS,
    ARMED,
    CAUGHT,
    DOMAIN,
    ENTITIES,
    FAULT,
    FAULTS,
    OCCUPIED,
    VACUUM,
)

PHONE = "notify.phone"
START = {ARMED: "on", CAUGHT: "0", FAULT: "none", FAULTS: "3", OCCUPIED: "off", VACUUM: "off"}


class Trap:
    """A trap in the ESPHome integration, a clock and a phone."""

    def __init__(self, hass, freezer):
        self.hass, self.freezer = hass, freezer
        self.messages = async_mock_service(hass, "notify", "send_message")
        esphome = MockConfigEntry(domain="esphome")
        esphome.add_to_hass(hass)
        self.device = dr.async_get(hass).async_get_or_create(
            config_entry_id=esphome.entry_id, identifiers={("esphome", "trap")}, name="Rat Trap"
        )
        # Renamed by the user, so nothing may depend on the entity ID
        self.ids = {
            key: er.async_get(hass)
            .async_get_or_create(
                key[0],
                "esphome",
                key[1],
                config_entry=esphome,
                device_id=self.device.id,
                original_name=key[1],
                suggested_object_id=f"kitchen_{index}",
            )
            .entity_id
            for index, key in enumerate(sorted(ENTITIES))
        }
        self.entry = None

    async def start(self, alerts=ALERTS):
        self.entry = MockConfigEntry(
            domain=DOMAIN,
            title="Rat Trap",
            data={"device_id": self.device.id},
            options={"targets": [PHONE], "alerts": alerts},
        )
        self.entry.add_to_hass(self.hass)
        await self.hass.config_entries.async_setup(self.entry.entry_id)
        await self.hass.async_block_till_done()

    async def set(self, states):
        for key, state in states.items():
            self.hass.states.async_set(self.ids[key], state)
        await self.hass.async_block_till_done()

    async def wait(self, **duration):
        self.freezer.tick(timedelta(**duration))
        async_fire_time_changed(self.hass, dt_util.utcnow())
        await self.hass.async_block_till_done()

    async def mornings(self, days):
        for _ in range(days):
            await self.wait(hours=20)
            await self.wait(hours=4)

    def sent(self):
        """Return the titles sent since the last call."""
        titles = [call.data["title"].removeprefix("Rat Trap: ") for call in self.messages]
        assert all(call.data["entity_id"] == [PHONE] for call in self.messages)
        self.messages.clear()
        return titles


@pytest.fixture
async def trap(hass, freezer):
    await hass.config.async_set_time_zone("UTC")
    freezer.move_to("2026-12-02 12:00:00+00:00")
    hass.config.components.update({"esphome", "notify"})
    trap = Trap(hass, freezer)
    await trap.set(START)
    return trap


OFFLINE = dict.fromkeys(ENTITIES, "unavailable")


async def test_caught(trap):
    await trap.start()
    await trap.set({CAUGHT: "1"})
    assert "1 caught" in trap.messages[0].data["message"]
    assert trap.sent() == ["caught"]
    await trap.set({CAUGHT: "0"})
    assert trap.sent() == []


async def test_outage_sends_nothing_twice_and_misses_nothing(trap):
    await trap.start()
    await trap.set({CAUGHT: "1"})
    trap.sent()
    await trap.set(OFFLINE)
    await trap.set({**START, CAUGHT: "1"})
    await trap.wait(seconds=3)
    assert trap.sent() == []
    await trap.set(OFFLINE)
    # The count arrives before the text
    await trap.set({FAULTS: "4", CAUGHT: "2"})
    await trap.set({FAULT: "Relay stuck"})
    await trap.wait(seconds=3)
    assert trap.messages[-1].data["message"].startswith("Relay stuck. ")
    assert trap.sent() == ["caught", "fault"]


async def test_fault_while_home_assistant_restarts(hass, trap):
    await trap.start()
    await hass.config_entries.async_unload(trap.entry.entry_id)
    await trap.set({FAULT: "Relay stuck", FAULTS: "4"})
    await hass.config_entries.async_setup(trap.entry.entry_id)
    await trap.wait(seconds=3)
    assert trap.sent() == ["fault"]
    await hass.config_entries.async_reload(trap.entry.entry_id)
    await trap.wait(seconds=3)
    assert trap.sent() == []


async def test_offline(trap):
    await trap.start()
    await trap.set(OFFLINE)
    await trap.wait(minutes=9)
    await trap.set(START)
    await trap.wait(minutes=9)
    assert trap.sent() == []
    await trap.set(OFFLINE)
    await trap.wait(minutes=11)
    await trap.wait(minutes=11)
    assert trap.sent() == ["offline"]


async def test_offline_since_start(trap):
    await trap.set(OFFLINE)
    await trap.start()
    await trap.wait(minutes=11)
    assert trap.sent() == ["offline"]


async def visit(trap, run=False):
    await trap.wait(minutes=10)
    await trap.set({OCCUPIED: "on"})
    if run:
        await trap.set({VACUUM: "on"})
        await trap.wait(seconds=8)
        await trap.set({VACUUM: "off"})
    await trap.set({OCCUPIED: "off"})
    await trap.wait(seconds=61)


async def test_visited(trap):
    await trap.start()
    await visit(trap)
    assert trap.sent() == ["visited"]
    await visit(trap, run=True)
    assert trap.sent() == []
    # Shortly after a run
    await trap.set({OCCUPIED: "on"})
    await trap.set({OCCUPIED: "off"})
    await trap.wait(seconds=61)
    assert trap.sent() == []
    await trap.set({ARMED: "off"})
    await visit(trap)
    assert trap.sent() == []


async def test_bait(hass, trap):
    await trap.start(["bait"])
    await trap.mornings(13)
    assert trap.sent() == []
    await hass.config_entries.async_reload(trap.entry.entry_id)
    await trap.mornings(2)
    assert trap.sent() == ["check the bait"]
    await trap.mornings(10)
    await visit(trap)
    await trap.mornings(13)
    assert trap.sent() == []


async def test_every_morning(trap):
    await trap.start(["empty", "maintenance"])
    await trap.mornings(1)
    assert trap.sent() == []
    await trap.set({CAUGHT: "2"})
    await trap.mornings(2)
    assert trap.sent() == ["empty the canister"] * 2
    await trap.set({CAUGHT: "0"})
    trap.freezer.move_to("2026-12-31 12:00:00+00:00")
    await trap.mornings(2)
    assert trap.sent() == ["maintenance"]


async def test_renamed_entity(hass, trap):
    await trap.start()
    er.async_get(hass).async_update_entity(trap.ids[CAUGHT], new_entity_id="number.new")
    trap.ids[CAUGHT] = "number.new"
    await trap.wait(seconds=1)
    await trap.set({CAUGHT: "1"})
    assert trap.sent() == ["caught"]


async def test_setup_form(hass, trap):
    form = await hass.config_entries.flow.async_init(DOMAIN, context={"source": "user"})
    assert form["type"] is FlowResultType.FORM
    other = dr.async_get(hass).async_get_or_create(
        config_entry_id=trap.device.config_entry_id,
        identifiers={("esphome", "lamp")},
    )
    answers = {"targets": [PHONE], "alerts": ["caught"]}
    configure = hass.config_entries.flow.async_configure
    form = await configure(form["flow_id"], {"device_id": other.id, **answers})
    assert form["errors"] == {"device_id": "not_a_trap"}
    done = await configure(form["flow_id"], {"device_id": trap.device.id, **answers})
    assert done["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    entry = done["result"]
    assert entry.state is ConfigEntryState.LOADED
    assert entry.title == "Rat Trap"

    form = await hass.config_entries.flow.async_init(DOMAIN, context={"source": "user"})
    again = await configure(form["flow_id"], {"device_id": trap.device.id, **answers})
    assert again["reason"] == "already_configured"

    form = await hass.config_entries.options.async_init(entry.entry_id)
    await hass.config_entries.options.async_configure(
        form["flow_id"], {"targets": [PHONE], "alerts": ["fault"]}
    )
    await hass.async_block_till_done()
    await trap.set({CAUGHT: "1"})
    assert trap.sent() == []
    assert await hass.config_entries.async_remove(entry.entry_id)


async def test_missing_trap(hass, trap):
    er.async_get(hass).async_remove(trap.ids[FAULT])
    await trap.start()
    assert trap.entry.state is ConfigEntryState.SETUP_RETRY
