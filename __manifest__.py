{
    'name': 'AssetFlow',
    'version': '17.0.1.0.0',
    'category': 'Inventory',
    'summary': 'Enterprise Asset & Resource Management System',
    'description': """
Enterprise Asset & Resource Management System
Track, Allocate, Maintain and Audit Assets
""",

    'author': 'Mansi Premani',
    'license': 'LGPL-3',

    'depends': [
        'base',
        'mail',
    ],

    'data': [
        'security/ir.model.access.csv',

        'views/menu.xml',
        'views/asset_views.xml',
    ],

    'application': True,
    'installable': True,
    'auto_install': False,
}