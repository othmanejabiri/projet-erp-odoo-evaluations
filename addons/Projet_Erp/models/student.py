from odoo import models, fields

class Student(models.Model):
    _name = 'projet.erp.student'
    _description = 'Etudiant Projet ERP'
    _order = 'name'

    name = fields.Char(string='Nom et Prénom', required=True)
    parent_email = fields.Char(string='Email Parent')
    class_id = fields.Many2one('projet.erp.classroom', string='Classe', required=True)
