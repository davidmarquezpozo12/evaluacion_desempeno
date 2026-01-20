from odoo import models, fields, api

class EvaluacionDesempeno(models.Model):
    _name = 'evaluacion.desempeno'
    _description = 'Evaluación de Desempeño de Empleados'

    name = fields.Char(
        string='Título de la Evaluación',
        required=True
    )

    employee_id = fields.Many2one(
        'hr.employee',
        string='Empleado',
        required=True
    )

    evaluation_date = fields.Date(
        string='Fecha de Evaluación',
        default=fields.Date.today
    )

    score = fields.Integer(
        string='Puntuación',
        required=True
    )

    comments = fields.Text(
        string='Comentarios del Evaluador'
    )

    state = fields.Selection([
        ('pending', 'Pendiente'),
        ('in_progress', 'En proceso'),
        ('done', 'Finalizado'),
    ], string='Estado', default='pending')

    @api.constrains('score')
    def _check_score(self):
        for record in self:
            if record.score < 1 or record.score > 10:
                raise ValueError('La puntuación debe estar entre 1 y 10')
