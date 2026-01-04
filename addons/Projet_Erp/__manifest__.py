{
    'name': 'Projet ERP',
    'version': '5.0',
    'category': 'Education',
    'summary': 'Gestion des évaluations (Projet ERP) - V3',
    'description': """
        Module Projet ERP pour la gestion des évaluations.
        Inclut:
        - Classes (5IIR G1-10)
        - Types d'évaluation (Devoir, TP, Examen, Projet)
        - Notes et Commentaires
        - Rapports PDF
        - Graphiques
        - Mentions et Couleurs
    """,
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/data.xml',
        'data/mention_data.xml',
        'data/subject_data.xml',
        'data/email_template.xml',
        'data/projet.erp.student.csv',
        'views/evaluation_views.xml',
        'views/classroom_views.xml',
        'views/student_views.xml',
        'views/evaluation_type_views.xml',
        'views/mention_views.xml',
        'views/subject_views.xml',
        'reports/evaluation_report.xml',
    ],
    'application': True,
    'license': 'LGPL-3',
}
