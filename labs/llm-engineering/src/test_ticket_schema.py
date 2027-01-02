
import unittest

from pydantic import ValidationError

from ticket_schema import SupportTicket


class TestSupportTicketSchema(unittest.TestCase):

    def setUp(self):
        self.valid_ticket = {
            "customer_name": "John",
            "category": "Billing",
            "priority": "High",
            "sentiment": "Negative",
            "requires_human_review": True,
            "summary": "Customer reports a duplicate subscription charge.",
        }

    def test_valid_ticket_is_accepted(self):
        ticket = SupportTicket.model_validate(self.valid_ticket)

        self.assertEqual(ticket.customer_name, "John")
        self.assertEqual(ticket.category.value, "Billing")
        self.assertEqual(ticket.priority.value, "High")

    def test_invalid_priority_is_rejected(self):
        invalid_ticket = self.valid_ticket.copy()
        invalid_ticket["priority"] = "Urgent"

        with self.assertRaises(ValidationError):
            SupportTicket.model_validate(invalid_ticket)

    def test_missing_mandatory_field_is_rejected(self):
        incomplete_ticket = self.valid_ticket.copy()
        del incomplete_ticket["customer_name"]

        with self.assertRaises(ValidationError):
            SupportTicket.model_validate(incomplete_ticket)

    def test_unexpected_field_is_rejected(self):
        unexpected_field_ticket = self.valid_ticket.copy()
        unexpected_field_ticket["department"] = "Customer Success"

        with self.assertRaises(ValidationError):
            SupportTicket.model_validate(unexpected_field_ticket)


if __name__ == "__main__":
    unittest.main()
