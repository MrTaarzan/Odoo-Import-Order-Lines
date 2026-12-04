from odoo import models


class SaleOrder(models.Model):
	_inherit = 'sale.order'
	
	def action_open_import_wizard(self):
		"""Action button for Wizard"""
		return {
			'name': 'Import Order Line',
			'type': 'ir.actions.act_window',
			'res_model': 'order.line.import.wizard',
			'view_mode': 'form',
			'target': 'new',
			'context': {'order_id': self.id},
		}