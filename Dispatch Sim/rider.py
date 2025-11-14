"""
The rider module contains the Rider class. It also contains
constants that represent the status of the rider.

=== Constants ===
WAITING: A constant used for the waiting rider status.
CANCELLED: A constant used for the cancelled rider status.
SATISFIED: A constant used for the satisfied rider status
"""

from location import Location

WAITING = "waiting"
CANCELLED = "cancelled"
SATISFIED = "satisfied"


class Rider:
    """A rider for a ride-sharing service.

    === Attributes ===
    id: A unique identifier for the rider.
    status: The current status of the rider.
    patience: The patience value of the rider.
    origin: The original location of the rider
    destination: The destination location of the rider.
    """
    status: str
    id: str
    patience: int
    origin: Location
    destination: Location

    def __init__(self, identifier: str, patience: int, origin: Location,
                 destination: Location) -> None:
        """Initialize a Rider.

        """
        self.status = WAITING
        self.id = identifier
        self.patience = patience
        self.origin = origin
        self.destination = destination

    def set_satisfied(self) -> None:
        """Sets rider status to satisfied

        """
        self.status = SATISFIED

    def set_cancelled(self) -> None:
        """Sets rider status to cancelled

        """
        self.status = CANCELLED

    def set_waiting(self) -> None:
        """Sets rider status to waiting

        """
        self.status = WAITING

    def __str__(self) -> str:
        """Return a string representation.

        """
        return self.id


if __name__ == '__main__':
    import python_ta

    python_ta.check_all(config={'extra-imports': ['location']})
