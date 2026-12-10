# Copyright 2026 LeapAI (https://leapai.ai)
# License OPL-1 (https://www.odoo.com/documentation/master/legal/licenses.html).
from odoo import _, fields, models

from .odoo_compat import reload_after


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    muqeem_moi_number = fields.Char(related="company_id.muqeem_moi_number", readonly=False)

    def action_muqeem_purge_sandbox(self):
        self.ensure_one()
        counts = self.env["muqeem.request"]._muqeem_purge_sandbox()
        msg = _("Deleted %(requests)s sandbox request(s), %(attachments)s document(s), %(employees)s test employee(s).", **counts)
        return self._muqeem_notify(_("Sandbox data purged"), msg, "success")

    def _muqeem_notify(self, title, message, kind):
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": reload_after({"title": title, "message": message, "type": kind, "sticky": kind == "danger"}),
        }
