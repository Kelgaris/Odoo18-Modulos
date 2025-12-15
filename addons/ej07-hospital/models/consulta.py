
from odoo import models, fields

class Consulta(models.Model):
    
    # Nombre y descripción del modelo
    _name = "hospital.consulta"
    _description = "Consulta Médica del Hospital"
    
    # Relacion Many2one con Paciente y Medico
    paciente_id = fields.Many2one(
        "hospital.paciente",
        string="Paciente",
        required=True
    )
    
    medico_id = fields.Many2one(
        "hospital.medico",
        string="Medico",
        required=True
    )
    
    # Campos del modelo
    diagnostico = fields.Text("Diagnóstico")