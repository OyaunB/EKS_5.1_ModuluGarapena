{
    'name': "Akademia",
    'summary': "Ikastaroak eta saioak kudeatzeko modulua",
    'description': """
Akademia moduluak entrenamenduak kudeatzeko balio du:
ikastaroak, saioak eta asistentzia.
    """,
    'author': "Benat",
    'website': "https://www.adibidea.eus",
    'category': 'Education',
    'version': '19.0.1.0.0',
    'license': 'LGPL-3',
    'depends': ['base'],
'data': [
    'security/ir.model.access.csv',
    'views/akademia_ikastaroa_views.xml',
    'views/akademia_saioa_views.xml',
    'views/res_partner_views.xml',
    'data/akademia_ikastaroa_data.xml',
],
    'application': True,
}
