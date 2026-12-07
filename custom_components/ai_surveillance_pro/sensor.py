from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers import entity_registry as er

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([FrigateDiscovery(entry.entry_id)], True)

class FrigateDiscovery(SensorEntity):
    _attr_name = "AI Surveillance PRO Frigate entiteter"
    _attr_icon = "mdi:cctv"
    _attr_should_poll = True

    def __init__(self, entry_id):
        self._attr_unique_id = entry_id + "_discovery"

    async def async_update(self):
        registry = er.async_get(self.hass)
        entities = sorted(e.entity_id for e in registry.entities.values()
                          if e.platform == "frigate" and not e.disabled_by)
        self._attr_native_value = len(entities)
        self._attr_extra_state_attributes = {
            "kameraer": [e for e in entities if e.startswith("camera.")],
            "sensorer": [e for e in entities if e.startswith(("sensor.", "binary_sensor."))],
            "kontakter": [e for e in entities if e.startswith("switch.")],
        }
