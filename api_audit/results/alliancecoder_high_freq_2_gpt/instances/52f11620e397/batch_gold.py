def _convert_bodies(self):
    # Convert `Body` to `Particle` and `RigidBody`
    bodylist = []
    for body in self.bodies:
        if body.is_rigidbody:
            rb = RigidBody(body.name, body.masscenter, body.frame, body.mass,
                (body.central_inertia, body.masscenter))
            rb.potential_energy = body.potential_energy
            bodylist.append(rb)
        else:
            part = Particle(body.name, body.masscenter, body.mass)
            part.potential_energy = body.potential_energy
            bodylist.append(part)
    return bodylist
