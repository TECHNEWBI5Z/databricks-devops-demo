import unittest

from ticket_utils import count_open_tickets


class TestTicketUtils(unittest.TestCase):

    def test_counts_open_tickets(self):
        tickets = [
            {"ticket_id": 101, "status": "Open"},
            {"ticket_id": 102, "status": "Closed"},
            {"ticket_id": 103, "status": "Open"},
        ]

        self.assertEqual(count_open_tickets(tickets), 2)

    def test_empty_list_returns_zero(self):
        self.assertEqual(count_open_tickets([]), 0)

    def test_no_open_tickets_returns_zero(self):
        tickets = [
            {"ticket_id": 104, "status": "Closed"},
        ]

        self.assertEqual(count_open_tickets(tickets), 0)


if __name__ == "__main__":
    unittest.main()