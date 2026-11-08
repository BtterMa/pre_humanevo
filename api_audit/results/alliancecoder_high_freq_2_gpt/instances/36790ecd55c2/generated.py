def apply_load(self, order, load):
    from sympy import sympify

    if order == -1:
        if hasattr(self, "_distributed_load") and self._distributed_load:
            raise ValueError("A distributed load already exists on the cable.")

        label, x, y, magnitude, direction = load
        x = sympify(x)
        y = sympify(y)
        magnitude = sympify(magnitude)
        direction = sympify(direction)

        if not hasattr(self, "_loads"):
            self._loads = {}

        if label in self._loads:
            raise ValueError("A point load with the same label already exists.")

        x_min = sympify(min(self._left_support[0], self._right_support[0]))
        x_max = sympify(max(self._left_support[0], self._right_support[0]))
        y_min = sympify(min(self._left_support[1], self._right_support[1]))
        y_max = sympify(max(self._left_support[1], self._right_support[1]))

        if (x < x_min) is True or (x > x_max) is True or (y < y_min) is True or (y > y_max) is True:
            raise ValueError("The load is positioned outside the supports.")

        self._loads[label] = [x, y, magnitude, direction]

    elif order == 0:
        if hasattr(self, "_loads") and self._loads:
            raise ValueError("Point loads already exist on the cable.")

        label, magnitude = load
        magnitude = sympify(magnitude)

        if not hasattr(self, "_distributed_load"):
            self._distributed_load = {}

        if self._distributed_load:
            raise ValueError("A distributed load already exists on the cable.")

        self._distributed_load[label] = magnitude

    else:
        raise ValueError("Order should be -1 for point loads or 0 for distributed loads.")
