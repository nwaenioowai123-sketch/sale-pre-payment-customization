# from odoo import http


# class SalePrePaymentCustomization(http.Controller):
#     @http.route('/sale_pre_payment_customization/sale_pre_payment_customization', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/sale_pre_payment_customization/sale_pre_payment_customization/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('sale_pre_payment_customization.listing', {
#             'root': '/sale_pre_payment_customization/sale_pre_payment_customization',
#             'objects': http.request.env['sale_pre_payment_customization.sale_pre_payment_customization'].search([]),
#         })

#     @http.route('/sale_pre_payment_customization/sale_pre_payment_customization/objects/<model("sale_pre_payment_customization.sale_pre_payment_customization"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('sale_pre_payment_customization.object', {
#             'object': obj
#         })

