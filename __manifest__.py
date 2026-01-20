{
    'name': 'Evaluación de Desempeño',
    'version': '1.0',
    'summary': 'Módulo de evaluación de desempeño de empleados',
    'category': 'Human Resources',
    'author': 'David Márquez Pozo',
    'website': 'https://github.com/tuusuario',
    'license': 'LGPL-3',
    'depends': ['base', 'hr'],
    'icon': '/evaluacion_desempeno/static/description/icon53.png',
    'data': [
        'security/ir.model.access.csv',
        'views/evaluacion_desempeno_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            '/evaluacion_desempeno/static/src/css/styles.css',
        ],
    },
    'application': True,
    'installable': True,
}
