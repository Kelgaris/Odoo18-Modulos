# -*- coding: utf-8 -*-
# from odoo import http


# class Ej07-hospital(http.Controller):
#     @http.route('/ej07-hospital/ej07-hospital', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ej07-hospital/ej07-hospital/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ej07-hospital.listing', {
#             'root': '/ej07-hospital/ej07-hospital',
#             'objects': http.request.env['ej07-hospital.ej07-hospital'].search([]),
#         })

#     @http.route('/ej07-hospital/ej07-hospital/objects/<model("ej07-hospital.ej07-hospital"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ej07-hospital.object', {
#             'object': obj
#         })

