"""Dispatcher for the simulation"""

from typing import Optional
from driver import Driver
from rider import Rider


class Dispatcher:
    """A dispatcher fulfills requests from riders and drivers for a
    ride-sharing service.

    When a rider requests a driver, the dispatcher assigns a driver to the
    rider. If no driver is available, the rider is placed on a waiting
    list for the next available driver. A rider that has not yet been
    picked up by a driver may cancel their request.

    When a driver requests a rider, the dispatcher assigns a rider from
    the waiting list to the driver. If there is no rider on the waiting list
    the dispatcher does nothing. Once a driver requests a rider, the driver
    is registered with the dispatcher, and will be used to fulfill future
    rider requests.


    === Attributes ===
    waiting_list: A list of waiting riders.
    available_drivers: A list of idle drivers.
    """
    _waiting_list: list[Rider]
    _available_drivers: list[Driver]

    def __init__(self) -> None:
        """Initialize a Dispatcher.

        """
        self._waiting_list = []
        self._available_drivers = []

    def __str__(self) -> str:
        """Return a string representation.

        """
        return str((self._waiting_list, self._available_drivers))

    def request_driver(self, rider: Rider) -> Optional[Driver]:
        """Return a driver for the rider, or None if no driver is available.

        Add the rider to the waiting list if there is no available driver.

        """
        # Get all idle drivers
        not_idle = [drivers for drivers in self._available_drivers if
                    drivers.is_idle]

        # If there are no idle drivers add the rider to waiting list
        if not not_idle:
            self._waiting_list.append(rider)
            return None
        else:
            # Otherwise find the closest driver and return
            y = not_idle[0]
            for item in not_idle:
                if item.get_travel_time(rider.origin) < y.get_travel_time(
                        rider.origin):
                    y = item
            return y

    def request_rider(self, driver: Driver) -> Optional[Rider]:
        """Return a rider for the driver, or None if no rider is available.

        If this is a new driver, register the driver for future rider requests.

        """
        # Added to the list of available drivers
        if driver not in self._available_drivers:
            self._available_drivers.append(driver)

        # If available rider, return the oldest appended
        if self._waiting_list:
            return self._waiting_list.pop(0)
        else:
            return None

    def cancel_ride(self, rider: Rider) -> None:
        """Cancel the ride for rider.

        """
        rider.set_cancelled()
        if rider in self._waiting_list:
            self._waiting_list.remove(rider)


if __name__ == '__main__':
    import python_ta

    python_ta.check_all(config={'extra-imports': ['typing', 'driver', 'rider']})
