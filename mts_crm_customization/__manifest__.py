{
    'name': 'MTS CRM Customization',
    'version': '18.0.1.0.0',
    'summary': 'Additional customer information for CRM leads',
    'description': '''
        Custom CRM module for My Tecsys technical assignment.
        Adds customer fields and business logic to CRM leads.
    ''',
    'author': 'Sumiran Kamde',
    'category': 'Sales/CRM',
    'depends': ['crm'],
    'data': [
        'views/crm_lead_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
