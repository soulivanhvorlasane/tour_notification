{
    'name': 'Tour Notification',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Provides real-time notifications for new tour bookings.',
    'description': """
        Tour Notification System:
        - Sends real-time audio and visual alerts to admins via the Odoo Bus when a new booking is created.
    """,
    'author': 'Your Company',
    'depends': ['base', 'bus', 'web', 'tour_package'],
    'data': [],
    'assets': {
        'web.assets_backend': [
            'tour_notification/static/src/js/booking_notify.js',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
