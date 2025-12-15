
from odoo import models, fields

class Medico(models.Model):
    
    # Nombre y descripción del modelo
    _name="hospital.medico"
    _description="Médico del Hospital"
    
    # Campos del modelo
    nombre = fields.Char("Nombre", required=True)
    apellidos = fields.Char("Apellidos", required=True)
    num_colegiado = fields.Char("Número de Colegiado", required=True)
    
    # Relación One2many con el modelo Consulta
    consulta_ids = fields.One2many(
        "hospital.consulta",
        "medico_id",
        string="Consultas realizadas"
    )