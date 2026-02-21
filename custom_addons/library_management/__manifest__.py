{
    'name': 'Odoo Library Management',
    'summary': 'Odoo Library Management System',
    'description': """Simple Library Management System in Odoo""",
    'version': '19.0.0.1',
    'category': 'Others',
    'website': 'https://www.odoo.com/page/libraries',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/library_book_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}