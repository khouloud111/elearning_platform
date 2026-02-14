{
    'name': 'eLearning Custom',
    'version': '1.0',
    'category': 'eLearning',
    'summary': 'Link courses to products and generate quotes on enrollment',
    'depends': [
        'website_slides',
        'sale',
        'account',
    ],
    'data': [
        'views/slide_channel_views.xml',
    ],
    'installable': True,
    'application': False,
}
