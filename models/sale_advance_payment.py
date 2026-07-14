from odoo import models, fields


class SaleAdvancePayment(models.TransientModel):
    _name = "sale.advance.payment"
    _description = "Sale Advance Payment"

    sale_order_id = fields.Many2one(
        "sale.order",
        string="Sale Order",
        required=True
    )

    partner_id = fields.Many2one(
        "res.partner",
        string="Customer",
        required=True
    )

    amount = fields.Monetary(
        string="Amount",
        required=True
    )

    currency_id = fields.Many2one(
        "res.currency",
        related="sale_order_id.currency_id"
    )

    journal_id = fields.Many2one(
        "account.journal",
        string="Journal",
        required=True,
        domain=[
            ("type", "in", ["bank", "cash"])
        ]
    )

    def action_create_payment(self):
        payment = self.env["account.payment"].create({

            "payment_type": "inbound",

            "partner_type": "customer",

            "partner_id":
                self.partner_id.id,

            "amount":
                self.amount,

            "currency_id":
                self.currency_id.id,

            "journal_id":
                self.journal_id.id,

            "payment_reference":
                self.sale_order_id.name,
            "memo":
                self.sale_order_id.name,

        })

        payment.action_post()
        payment.action_validate()

        return {
            "type": "ir.actions.act_window",
            "name": "Payment",
            "res_model": "account.payment",
            "view_mode": "form",
            "res_id": payment.id,
        }




