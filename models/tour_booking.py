from odoo import models, api
import logging
_logger = logging.getLogger(__name__)

class TourBooking(models.Model):
    _inherit = 'tour.booking'

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for record in records:
            message = f"New booking confirmed: {record.package_id.name}, {record.seats} seat(s), total {record.total_price}"
            _logger.info("Tour Notification: Sending bus event for booking %s", record.id)
            self.env['bus.bus']._sendone(
                'admin_channel',
                'new_booking',
                {
                    'booking_id': record.id,
                    'message': message
                }
            )
        return records
