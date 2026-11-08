def _convert_bodies(self):
    converted = []
    for body in self.bodies:
        if isinstance(body, Body):
            # A Body without a frame behaves like a Particle; otherwise RigidBody.
            if not body.is_rigidbody:
                p = Particle(body.name, body.masscenter, body.mass)
                p.potential_energy = body.potential_energy
                converted.append(p)
            else:
                rb = RigidBody(body.name, body.masscenter, body.frame,
                               body.mass, (body.central_inertia, body.masscenter))
                rb.potential_energy = body.potential_energy
                converted.append(rb)
        else:
            converted.append(body)
    return converted
