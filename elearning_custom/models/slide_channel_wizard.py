from odoo import models, api
from odoo.exceptions import UserError

class SlideChannelInvite(models.TransientModel):
    _inherit = 'slide.channel.invite'

    def action_invite(self):
        # Appel du comportement standard eLearning
        res = super().action_invite()

        channel = self.channel_id
        product = channel.product_id

        if not product:
            raise UserError("Aucun produit lié à ce cours.")

        if not self.env.user.email:
            raise UserError("Configurez votre email utilisateur.")

        SaleOrder = self.env['sale.order']

        for partner in self.partner_ids:

            
            order = SaleOrder.create({
                'partner_id': partner.id,
                'order_line': [(0, 0, {
                    'product_id': product.product_variant_id.id,
                    'product_uom_qty': 1,
                    'price_unit': product.list_price,
                    'name': channel.name,
                })]
            })

            
            order.action_confirm()

            #Création facture
            invoice_vals = order._prepare_invoice()
            invoice = self.env['account.move'].create(invoice_vals)
            invoice.action_post()

            # Envoi facture par email
            template = self.env.ref(
               'account.email_template_edi_invoice',
              raise_if_not_found=False
            )
            if template:
                template.send_mail(invoice.id, force_send=True)

        return res