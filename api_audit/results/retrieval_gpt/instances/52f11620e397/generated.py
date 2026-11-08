def _convert_bodies(self):
    """Convert `Body` to `Particle` and `RigidBody`.

    Convert bodies in the system to particles or rigid bodies as necessary.


    Parameters: None


    Raises: None


    Returns: list A list containing converted bodies. Each element in the list is either a Particle or a RigidBody object, depending on the type of the original body.
    """
    converted = []
    bodies = getattr(self, "bodies", [])

    for body in bodies:
        if isinstance(body, (Particle, RigidBody)):
            converted.append(body)
            continue

        # New-style Body in sympy.physics.mechanics can expose either:
        # - is_rigidbody / is_particle flags
        # - central_point/mass and frame (rigid body)
        # - point/mass (particle)
        is_rb = getattr(body, "is_rigidbody", None)
        is_pt = getattr(body, "is_particle", None)

        if is_rb is True:
            name = getattr(body, "name", None)
            masscenter = getattr(body, "masscenter", None) or getattr(body, "central_point", None)
            frame = getattr(body, "frame", None)
            mass = getattr(body, "mass", None)
            inertia = getattr(body, "inertia", None)
            converted.append(RigidBody(name, masscenter, frame, mass, inertia))
        elif is_pt is True:
            name = getattr(body, "name", None)
            point = getattr(body, "point", None) or getattr(body, "masscenter", None) or getattr(body, "central_point", None)
            mass = getattr(body, "mass", None)
            converted.append(Particle(name, point, mass))
        else:
            # Fallback via available attributes
            if hasattr(body, "frame") and (hasattr(body, "masscenter") or hasattr(body, "central_point")):
                name = getattr(body, "name", None)
                masscenter = getattr(body, "masscenter", None) or getattr(body, "central_point", None)
                frame = getattr(body, "frame", None)
                mass = getattr(body, "mass", None)
                inertia = getattr(body, "inertia", None)
                converted.append(RigidBody(name, masscenter, frame, mass, inertia))
            elif hasattr(body, "point") or hasattr(body, "masscenter") or hasattr(body, "central_point"):
                name = getattr(body, "name", None)
                point = getattr(body, "point", None) or getattr(body, "masscenter", None) or getattr(body, "central_point", None)
                mass = getattr(body, "mass", None)
                converted.append(Particle(name, point, mass))
            else:
                raise TypeError(
                    "The body list may only contain Body, RigidBody, or Particle elements."
                )

    return converted
