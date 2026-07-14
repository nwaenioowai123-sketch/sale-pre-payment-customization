from odoo import models, fields


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_open_advance_payment(self):
        print("**************")

        return {
            "name": "Advance Payment",
            "type": "ir.actions.act_window",
            "res_model": "sale.advance.payment",
            "view_mode": "form",
            "target": "new",
            "context": {
                "default_sale_order_id": self.id,
                "default_partner_id": self.partner_id.id,
                "default_amount": self.amount_total,
            }
        }

    payment_count = fields.Integer(
        compute="_compute_payment_count"
    )

    def _compute_payment_count(self):
        for order in self:
            payments = self.env["account.payment"].search([
                ("payment_reference", "=", order.name)
            ])

            order.payment_count = len(payments)

    def action_view_payment(self):
        self.ensure_one()

        payments = self.env["account.payment"].search([
            ("payment_reference", "=", self.name)
        ])

        return {
            "type": "ir.actions.act_window",
            "name": "Payments",
            "res_model": "account.payment",
            "view_mode": "list,form",
            "domain": [
                ("id", "in", payments.ids)
            ],
        }