"""Containers of objects"""


class Container:
    """A container that holds objects.

    This is an abstract class.  Only child classes should be instantiated.
    """

    def add(self, item: object) -> None:
        """Add <item> to this Container.

        """
        raise NotImplementedError("Implemented in a subclass")

    def remove(self) -> object:
        """Remove and return a single item from this Container.

        """
        raise NotImplementedError("Implemented in a subclass")

    def is_empty(self) -> bool:
        """Return True iff this Container is empty.

        """
        raise NotImplementedError("Implemented in a subclass")


class PriorityQueue(Container):
    """A queue of items that operates in priority order.

    Items are removed from the queue according to priority; the item with the
    highest priority is removed first. Ties are resolved in FIFO order,
    meaning the item which was inserted *earlier* is the first one to be
    removed.

    Priority is defined by the rich comparison methods for the objects in the
    container (__lt__, __le__, __gt__, __ge__).

    If x < y, then x has a *HIGHER* priority than y.

    All objects in the container must be of the same type.
    """

    # === Private Attributes ===
    _items: list

    #     The items stored in the priority queue.
    #
    # === Representation Invariants ===
    # _items is a sorted list, where the first item in the queue is the
    # item with the highest priority.

    def __init__(self) -> None:
        """Initialize an empty PriorityQueue.

        """
        self._items = []

    def remove(self) -> object:
        """Remove and return the next item from this PriorityQueue.

        Precondition: <self> should not be empty.

        >>> pq = PriorityQueue()
        >>> pq.add("red")
        >>> pq.add("blue")
        >>> pq.add("yellow")
        >>> pq.add("green")
        >>> pq.remove()
        'blue'
        >>> pq.remove()
        'green'
        >>> pq.remove()
        'red'
        >>> pq.remove()
        'yellow'
        """
        return self._items.pop(0)

    def is_empty(self) -> bool:
        """
        Return true iff this PriorityQueue is empty.

        >>> pq = PriorityQueue()
        >>> pq.is_empty()
        True
        >>> pq.add("thing")
        >>> pq.is_empty()
        False
        """
        return len(self._items) == 0

    def add(self, item: object) -> None:
        """Add <item> to this PriorityQueue.

        >>> pq = PriorityQueue()
        >>> pq.add("yellow")
        >>> pq.add("blue")
        >>> pq.add("red")
        >>> pq.add("yellow")
        >>> pq.add("yellow")
        >>> pq.add("green")
        >>> pq.add("blue")
        >>> pq.add("zzzzzz")
        >>> pq._items
        ['blue', 'blue', 'green', 'red', 'yellow', 'yellow', 'yellow', 'zzzzzz']
        """
        # If the item's priority is lowest then add to end
        if self.is_empty() or self._items[-1] <= item:
            self._items.append(item)
        else:
            for i in range(len(self._items)):
                # If item priority is less insert before
                if item < self._items[i]:
                    self._items.insert(i, item)
                    break
                # If item priority is equal insert after, ensure uniqueness
                if item == self._items[i] and self._items[i] != \
                        self._items[i + 1]:
                    self._items.insert(i + 1, item)
                    break


if __name__ == '__main__':
    import python_ta

    python_ta.check_all()
