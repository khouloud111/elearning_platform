from odoo import models, fields

class ElearningCourse(models.Model):
    _name = "elearning.course"
    _description = "Cours"

    name = fields.Char("Titre du cours", required=True)
    description = fields.Text("Description")
    active = fields.Boolean(default=True)