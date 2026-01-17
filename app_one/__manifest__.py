{
    'name': "App One",
    'author' : "Mohammed Ayman",
    'category': '',
    'version' :'17.0.0.1.0',
    'depends': ['base', 'sale_management','mail','account'
    ],
    'data': [
        'views/base_menu.xml',
        'views/property_view.xml',
        'views/owner_view.xml',
        'views/sale_order_view.xml',
        'views/property_history.xml',
        'reports/property_report.xml',
        'data/sequence.xml',
        'wizard/change_state.xml',
        'views/account_move_view.xml',
        'secuirty/security.xml',
        'secuirty/ir.model.access.csv'
    ],
    'assets':{
        'web.assets_backend':[
            'app_one/static/src/css/property.css',
            'app_one/static/src/components/listView/listVew.css',
            'app_one/static/src/components/listView/listVew.js',
            'app_one/static/src/components/listView/listVew.xml',
            'app_one/static/src/components/formView/formView.js',
            'app_one/static/src/components/formView/formView.xml'
                ],
        'web.report_assets_common':['app_one\static\src\css\property.css']

    },
    'application' : True
}