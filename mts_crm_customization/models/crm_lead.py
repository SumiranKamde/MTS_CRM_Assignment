from odoo import api, fields, models
from odoo.exceptions import ValidationError

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    # Additional customer fields

    customer_type = fields.Selection(
        [
            ('individual', 'Individual'),
            ('company', 'Company'),
        ],
        string='Customer Type',
        help='Select the type of customer.'
    )

    expected_budget = fields.Monetary(
        string='Expected Budget',
        currency_field='company_currency',
        required=True,
        default=0.0,
        help='Enter the expected customer budget.'
    )

    priority_level = fields.Selection(
        [
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High'),
        ],
        string='Priority Level',
        default='low',
        help='Priority based on the customer budget.'
    )

    follow_up_date = fields.Date(
        string='Follow-up Date',
        help='Select the next customer follow-up date.'
    )

    customer_requirements = fields.Text(
        string='Customer Requirements',
        help='Enter the requirements of the customer.'
    )

    # Automatically update priority in the form

    @api.onchange('expected_budget')
    def _onchange_expected_budget(self):
        if self.expected_budget > 500000:
            self.priority_level = 'high'

    # Warn the user about a past follow-up date

    @api.onchange('follow_up_date')
    def _onchange_follow_up_date(self):
        if (
            self.follow_up_date
            and self.follow_up_date < fields.Date.context_today(self)
        ):
            return {
                'warning': {
                    'title': 'Invalid Follow-up Date',
                    'message': (
                        'The follow-up date is earlier '
                        'than the current date.'
                    ),
                }
            }

    # Prevent negative budget values

    @api.constrains('expected_budget')
    def _check_expected_budget(self):
        for record in self:
            if record.expected_budget < 0:
                raise ValidationError(
                    'Expected Budget cannot be negative.'
                )

    # Enforce priority during record creation

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)

        for record in records:
            if record.expected_budget > 500000:
                record.priority_level = 'high'

        return records

    # Enforce priority during record updates

    def write(self, vals):
        result = super().write(vals)

        high_budget_records = self.filtered(
            lambda record:
            record.expected_budget > 500000
            and record.priority_level != 'high'
        )

        if high_budget_records:
            super(CrmLead, high_budget_records).write({
                'priority_level': 'high'
            })

        return result
