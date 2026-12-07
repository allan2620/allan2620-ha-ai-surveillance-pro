from homeassistant import config_entries

class SurveillanceFlow(config_entries.ConfigFlow, domain="ai_surveillance_pro"):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")
        if user_input is not None:
            return self.async_create_entry(title="AI Surveillance PRO", data={})
        return self.async_show_form(step_id="user")
