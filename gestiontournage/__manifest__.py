# -*- coding: utf-8 -*-
# fichier qui decrive le module

{
    'name' : 'Gestion Tournage',
    'version' : '1.2',
    'summary': 'Premier TP',
    'sequence': 1,
    'description': """
Le module qui sera developpé permetra de gerer une pharmacie
    """,
    'category': 'TP',
    'website': 'https://www.ucad.edu.sn',
    
    'depends' : ['base_setup'],
    'data': [
       #'security/ir.model.access.csv',
        'views/film-views.xml',
        'views/lieu-views.xml',
        'views/realisateur-views.xml',
        'views/societeproduction-view.xml',
        'views/tournage-views.xml',
        'views/views-menu.xml',
       
    ],
   
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
