from odoo import models, fields

class Subject(models.Model):
    _name = 'projet.erp.subject'
    _description = 'Matière Projet ERP'
    _order = 'name'

    name = fields.Char(string='Nom de la Matière', required=True)
