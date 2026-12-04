from openpyxl.reader.excel import load_workbook
from odoo import models,fields


class OrderLineImportWizard(models.TransientModel):
	"""Wizard for uploading Excel file"""
	_name = 'order.line.import.wizard'
	_description = 'Order Line Import Wizard'
	_transient = True
	
	file = fields.Binary(string='File')
	
	def action_import_lines(self):
		"""Action for import button"""
		workbook = load_workbook(self.file.open())
		sheet = workbook.active
		headers = []
		for cell in sheet[1]:
			headers.append(str(cell.value).strip().lower())
		rows = []
		for row in sheet.iter_rows(min_row=2, values_only=True):
			if any(row):
				rows.append(dict(zip(headers,row)))
		SaleOrderLine = self.env['sale.order.line']
		Product = self.env['product.product']
		Uom = self.env['uom.uom']
		print('Before For')
		for row in rows:
			product = Product.search([('product_tmpl_id.name','ilike',row.get('product name'))])
			uom = Uom.search([('name','=ilike',row.get('uom'))])
			
			print('Before if')
			
			if product:
				vals = {
					'order_id': self.env.context.get('order_id'),
					'product_id': product.id,
					'product_uom_qty': row.get('quantity'),
					'product_uom_id' : uom.id,
					'price_unit': row.get('price'),
					'name': row.get('description'),
				}
				print('Before Create')
				SaleOrderLine.create(vals)
	