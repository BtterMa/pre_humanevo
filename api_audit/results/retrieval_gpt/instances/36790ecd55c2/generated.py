def apply_load(self, order, load):
    """This method adds load to the cable."""
    from sympy import sympify

    order = sympify(order)

    if order not in (-1, 0):
        raise ValueError("Order must be -1 for point loads or 0 for distributed loads")

    if order == -1:
        if len(load) != 5:
            raise ValueError("Point load must be a tuple of (label, x, y, magnitude, direction)")
        label, x, y, magnitude, direction = load
        label = sympify(label)
        x = sympify(x)
        y = sympify(y)
        magnitude = sympify(magnitude)
        direction = sympify(direction)

        if magnitude <= 0:
            raise ValueError("Magnitude of load must be positive")

        if not hasattr(self, "_point_loads"):
            self._point_loads = {}

        if label in self._point_loads:
            raise ValueError("A point load with the same label already exists")

        self._point_loads[label] = (x, y, magnitude, direction)

    else:
        if len(load) != 2:
            raise ValueError("Distributed load must be a tuple of (label, magnitude)")
        label, magnitude = load
        label = sympify(label)
        magnitude = sympify(magnitude)

        if magnitude <= 0:
            raise ValueError("Magnitude of load must be positive")

        if not hasattr(self, "_distributed_load"):
            self._distributed_load = None

        if self._distributed_load is not None:
            raise ValueError("A distributed load already exists")

        if hasattr(self, "_point_loads") and self._point_loads:
            raise ValueError("A point load already exists")

        self._distributed_load = (label, magnitude)
