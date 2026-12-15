"""Print a one-line warning about deploying on a Friday.

Shipping at the end of the week does not end the week; it just
books the weekend with the one system that never takes a break.
"""

# Production has already accepted the calendar invite.
WEEKEND_BOOKING = (
    "Deploying on Friday is just scheduling your weekend with the one "
    "coworker who never clocks out: production."
)


def main() -> None:
    """Write the booking notice to standard output, exactly once."""
    print(WEEKEND_BOOKING)


if __name__ == "__main__":
    main()
