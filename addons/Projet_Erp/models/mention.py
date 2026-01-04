from odoo import models, fields

class Mention(models.Model):
    _name = 'projet.erp.mention'
    _description = 'Mention d\'Evaluation'
    _order = 'min_note desc'

    name = fields.Char(string='Mention', required=True)
    min_note = fields.Float(string='Note Minimale', required=True, help="La note minimale pour obtenir cette mention")
    color = fields.Selection([
        ('0', 'Rouge'),
        ('1', 'Orange'),
        ('2', 'Jaune'),
        ('3', 'Bleu ciel'),
        ('4', 'Bleu'),
        ('5', 'Violet'),
        ('6', 'Rose'),
        ('7', 'Cyan'),
        ('8', 'Gris'),
        ('9', 'Magenta'),
        ('10', 'Vert'),
    ], string='Couleur de Badge', default='0')
