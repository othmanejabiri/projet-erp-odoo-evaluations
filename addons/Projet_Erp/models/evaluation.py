from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Evaluation(models.Model):
    _name = 'projet.erp.evaluation'
    _description = 'Evaluation Projet ERP'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    def _get_customer_information(self):
        """ Provide customer info (parent email) for the email wizard """
        email_normalized = False
        return {
            record.id: {
                'email': record.student_id.parent_email,
                'phone': False,
                'mobile': False,
                'partner_id': False,
            } for record in self
        }

    name = fields.Char(string='Titre', required=True)
    
    # Linked to Student Model
    student_id = fields.Many2one('projet.erp.student', string='Etudiant', required=True)
    # Related fields for convenience
    student_name = fields.Char(related='student_id.name', string='Nom Etudiant', store=True)
    
    # Class is now related to the student's class, but editable if needed? 
    # Usually evaluation belongs to the student's class.
    # Let's keep it simple: defaulting to student's class.
    class_id = fields.Many2one('projet.erp.classroom', string='Classe', related='student_id.class_id', store=True, readonly=False)

    evaluation_type_id = fields.Many2one('projet.erp.evaluation.type', string='Type d\'examen', required=True)
    # Changed to readonly=False so it can be edited
    coefficient = fields.Float(related='evaluation_type_id.coefficient', string='Coeff', readonly=False, store=True)

    subject_id = fields.Many2one('projet.erp.subject', string='Matiere', required=True)
    teacher_name = fields.Char(string='Enseignant', default='Mr. Ait daoud Mohammed', required=True)
    
    note = fields.Float(string='Note')
    comment = fields.Text(string='Commentaire')
    date = fields.Date(string='Date', default=fields.Date.context_today)

    # Changed from Selection to Many2one
    mention_id = fields.Many2one('projet.erp.mention', string='Mention', compute='_compute_mention', store=True)

    @api.depends('note')
    def _compute_mention(self):
        for record in self:
            # Find the best mention: the first one where min_note <= record.note
            mention = self.env['projet.erp.mention'].search([
                ('min_note', '<=', record.note)
            ], order='min_note desc', limit=1)
            record.mention_id = mention

    @api.constrains('note')
    def _check_note(self):
        for record in self:
            if record.note < 0 or record.note > 20:
                raise ValidationError("La note doit être comprise entre 0 et 20.")

    def action_send_email(self):
        """ Ouvre le composeur d'email avec le template chargé (et la pièce jointe si possible) """
        self.ensure_one()
        
        # 1. Get Template
        template = self.env.ref('Projet_Erp.email_template_evaluation', raise_if_not_found=False)
        
        # 2. Try to generate PDF Attachment (Best Effort)
        attachment_ids = []
        try:
            report = self.env.ref('Projet_Erp.report_evaluation', raise_if_not_found=False)
            if report:
                pdf_content, _ = report._render_qweb_pdf(self.id)
                import base64
                attachment = self.env['ir.attachment'].create({
                    'name': f"Evaluation_{self.name.replace('/', '_')}.pdf",
                    'type': 'binary',
                    'datas': base64.b64encode(pdf_content),
                    'res_model': 'projet.erp.evaluation',
                    'res_id': self.id,
                    'mimetype': 'application/pdf',
                })
                attachment_ids.append(attachment.id)
        except Exception:
            # If PDF generation fails, we still open the email composer without the attachment
            pass

        # 3. Open Composer
        ctx = {
            'default_model': 'projet.erp.evaluation',
            'default_res_ids': [self.id],
            'default_use_template': bool(template),
            'default_template_id': template.id if template else False,
            'default_composition_mode': 'comment',
            'default_attachment_ids': attachment_ids,
            'force_email': True,
        }
        return {
            'type': 'ir.actions.act_window',
            'view_mode': 'form',
            'res_model': 'mail.compose.message',
            'views': [(False, 'form')],
            'view_id': False,
            'target': 'new',
            'context': ctx,
        }

