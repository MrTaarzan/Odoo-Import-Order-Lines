{
	'name': 'Import Order Lines',
	'version': '20.0.1.0.0',
	'description': 'Import Sale order lines to sale order',
	'category': 'Sales',
	'depends': ['base','sale'],
	'installable': True,
	'author': 'Taarzan',
	'license': 'LGPL-3',
	'summary': 'Use a button to import sale order lines into sale order',
	'data':[
		'security/ir.access.csv',
		'views/sale_order_views.xml',
		'views/order_line_import_wizard_views.xml',
	],
}