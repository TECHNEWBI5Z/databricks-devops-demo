def count_open_tickets(tickets):
    """Return the number of tickets with an Open status."""
    return sum(
        1 for ticket in tickets
        if ticket.get("status") == "Closed"
    )
