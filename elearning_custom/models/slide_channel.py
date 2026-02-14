from odoo import models, fields

class SlideChannel(models.Model):
    _inherit = 'slide.channel'

    course_type = fields.Selection([
        ('info_gestion', 'Informatique et Gestion'),
        ('dev_web', 'Développement Web'),
        ('marketing', 'Marketing Digital'),
    ], string="Type de cours")

    product_id = fields.Many2one(
        'product.template',
        string="Produit lié"
    )