"""Setup form: which trap, which phones and which alerts."""

from typing import Any

import probatio
from homeassistant.config_entries import (
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlow,
    OptionsFlowWithReload,
)
from homeassistant.const import CONF_DEVICE_ID
from homeassistant.core import callback
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import selector

from . import find_entities
from .const import ALERTS, CONF_ALERTS, CONF_TARGETS, DOMAIN, ENTITIES

OPTIONS = {
    probatio.Required(CONF_TARGETS): selector.EntitySelector(
        selector.EntitySelectorConfig(domain="notify", multiple=True)
    ),
    probatio.Required(CONF_ALERTS, default=ALERTS): selector.SelectSelector(
        selector.SelectSelectorConfig(options=ALERTS, multiple=True, translation_key=CONF_ALERTS)
    ),
}


class RatTrapConfigFlow(ConfigFlow, domain=DOMAIN):
    """Add the alerts of one trap."""

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        """Return the form to change the phones and alerts."""
        return RatTrapOptionsFlow()

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Ask for the trap, phones and alerts."""
        errors = {}
        if user_input is not None:
            device_id = user_input[CONF_DEVICE_ID]
            await self.async_set_unique_id(device_id)
            self._abort_if_unique_id_configured()
            device = dr.async_get(self.hass).async_get(device_id)
            if device and find_entities(self.hass, device_id).keys() == ENTITIES:
                return self.async_create_entry(
                    title=device.name_by_user or device.name or "Rat Trap",
                    data={CONF_DEVICE_ID: device_id},
                    options={key: user_input[key] for key in (CONF_TARGETS, CONF_ALERTS)},
                )
            errors[CONF_DEVICE_ID] = "not_a_trap"
        schema = probatio.Schema(
            {
                probatio.Required(CONF_DEVICE_ID): selector.DeviceSelector(
                    selector.DeviceSelectorConfig(integration="esphome")
                ),
                **OPTIONS,
            }
        )
        return self.async_show_form(
            step_id="user",
            data_schema=self.add_suggested_values_to_schema(schema, user_input),
            errors=errors,
        )


class RatTrapOptionsFlow(OptionsFlowWithReload):
    """Change the phones and alerts."""

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Ask for the phones and alerts."""
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        return self.async_show_form(
            step_id="init",
            data_schema=self.add_suggested_values_to_schema(
                probatio.Schema(OPTIONS), self.config_entry.options
            ),
        )
