from odoo import models, fields

class EvaluationType(models.Model):
    _name = 'projet.erp.evaluation.type'
    _description = 'Type d\'Evaluation Projet ERP'

    name = fields.Char(string='Type', required=True)
    coefficient = fields.Float(string='Coefficient', default=1.0)
