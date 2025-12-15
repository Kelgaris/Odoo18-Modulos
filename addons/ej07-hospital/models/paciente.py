# -*- coding: utf-8 -*-

from odoo import models, fields

class Paciente(models.Model):
    # Nombre y descripción del modelo
    _name = "hospital.paciente"
    _description = "Paciente del Hospital"
    
    # Campos del modelo
    nombre = fields.Char("Nombre", required=True)
    apellidos = fields.Char("Apellidos", required=True)
    sintomas = fields.Text("Síntomas")
    
    # Relación One2many con el modelo Consulta
    consulta_ids = fields.One2many(
        "hospital.consulta",
        "paciente_id",
        string = "Consultas realizadas"
    )