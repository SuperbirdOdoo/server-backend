# Copyright (C) 2021 Open Source Integrators
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models
from odoo.http import request


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    def session_info(self):
        """
        Based on the selected companies (cids),
        calculate the roles to enable.
        A role should be enabled only when it applies to all selected companies.
        """
        result = super().session_info()
        if self.env.user.role_line_ids:
            # ``request.cookies`` is sanitized by core (legacy "1,2,3" cookies are
            # converted to the "1-2-3" format), unlike ``request.httprequest.cookies``
            cids_str = request.cookies.get("cids", str(self.env.company.id))
            cids = [int(cid) for cid in cids_str.split("-")]
            self.env.user.with_context(active_company_ids=cids).set_groups_from_roles()
        return result
