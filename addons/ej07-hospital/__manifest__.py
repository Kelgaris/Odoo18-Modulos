# -*- coding: utf-8 -*-
{
    'name': "EJ07-Hospital",

    'summary': "Gestión de pacientes, médicos y consultas del hospital",
    'description': """
    Módulo para gestionar:
    - Pacientes: nombre, apellidos, síntomas.
    - Médicos: nombre, apellidos, número de colegiado.
    - Consultas: relación entre pacientes y médicos con diagnóstico.
    """,


    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/paciente.xml',
        'views/medico.xml',
        'views/consulta.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

