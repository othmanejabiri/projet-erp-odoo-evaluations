from odoo import models, fields, api

class Classroom(models.Model):
    _name = 'projet.erp.classroom'
    _description = 'Classe Projet ERP'

    name = fields.Char(string='Nom de la classe', required=True)
    level = fields.Selection([
        ('1', 'Niveau 1'),
        ('2', 'Niveau 2'),
        ('3', 'Niveau 3'),
        ('4', 'Niveau 4'),
        ('5', 'Niveau 5'),
    ], string='Niveau')
    student_count = fields.Integer(string='Nombre d\'étudiants', compute='_compute_student_count')
    average_grade = fields.Float(string='Moyenne de la Classe', compute='_compute_average_grade', store=True)

    # Link to students
    student_ids = fields.One2many('projet.erp.student', 'class_id', string='Etudiants')
    # Link to evaluations (needed for average computation)
    evaluation_ids = fields.One2many('projet.erp.evaluation', 'class_id', string='Evaluations')

    @api.depends('student_ids')
    def _compute_student_count(self):
        for record in self:
            record.student_count = len(record.student_ids)

    @api.depends('evaluation_ids.note')
    def _compute_average_grade(self):
        for record in self:
            if record.evaluation_ids:
                total_coeff = sum(e.coefficient for e in record.evaluation_ids)
                total_points = sum(e.note * e.coefficient for e in record.evaluation_ids)
                record.average_grade = total_points / total_coeff if total_coeff else 0.0
            else:
                record.average_grade = 0.0
    
    def action_compute_average(self):
        """ Recalcule la moyenne (bouton manuel si besoin) """
        self._compute_average_grade()
