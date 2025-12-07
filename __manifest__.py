# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    'name': 'To Do App',
    'author': "Ibrahim",
    'version': '17.0.0.1.0',
    'category': '',
    'depends': ['base','mail'],  #'sale_management','account_accountant' ,'mail'   seeeeee ok
    'data': [
        'security/ir.model.access.csv',
        'views/base_menu.xml',
        'views/todo_task_view.xml',
        
    ],

    
    
    'installable': True,
    'application': True,

}
