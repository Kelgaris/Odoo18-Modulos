from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date

class BibliotecaEjemplar(models.Model):
    _name = 'biblioteca.ejemplar'
    _description = 'Ejemplar de Comic'

    comic_id = fields.Many2one('biblioteca.comic', string='Cómic', required=True)
    socio_id = fields.Many2one('biblioteca.socio', string='Prestado a')
    fecha_prestamo = fields.Date('Fecha de préstamo')
    fecha_devolucion = fields.Date('Fecha de devolución prevista')
    estado = fields.Selection(
        [('disponible', 'Disponible'),
         ('prestado', 'Prestado')],
        string='Estado', default='disponible'
    )

    @api.constrains('fecha_prestamo', 'fecha_devolucion')
    def _check_dates(self):
        for record in self:
            if record.fecha_prestamo and record.fecha_prestamo > date.today():
                raise ValidationError('La fecha de préstamo no puede ser posterior a hoy.')
            if record.fecha_devolucion and record.fecha_devolucion < date.today():
                raise ValidationError('La fecha de devolución no puede ser anterior a hoy.')
