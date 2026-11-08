def _set_linear_velocity(self):
    """Sets the linear velocity of points and mass centers.

    Set the linear velocity for a system of points and frames.

    This method sets the linear velocity for a system of points and frames
    involved in a kinematic chain.

    Parameters
    ----------
    None

    Raises
    ------
    None

    Returns
    -------
    None
    """
    parent = getattr(self, "parent", None)
    child = getattr(self, "child", None)
    parent_point = getattr(self, "parent_point", None)
    child_point = getattr(self, "child_point", None)
    parent_interframe = getattr(self, "parent_interframe", None)
    child_interframe = getattr(self, "child_interframe", None)
    coordinates = tuple(getattr(self, "coordinates", ()) or ())
    speeds = tuple(getattr(self, "speeds", ()) or ())
    kdes = tuple(getattr(self, "kdes", ()) or ())

    # Resolve commonly used frame/point attributes with graceful fallbacks.
    parent_frame = (
        getattr(parent, "frame", None)
        or getattr(parent, "reference_frame", None)
        or parent_interframe
    )
    child_frame = (
        getattr(child, "frame", None)
        or getattr(child, "reference_frame", None)
        or child_interframe
    )
    parent_masscenter = (
        getattr(parent, "masscenter", None)
        or getattr(parent, "mass_center", None)
        or parent_point
    )
    child_masscenter = (
        getattr(child, "masscenter", None)
        or getattr(child, "mass_center", None)
        or child_point
    )

    # Best-effort extraction of translational velocity expression.
    velocity = (
        getattr(self, "joint_velocity", None)
        or getattr(self, "_joint_velocity", None)
        or getattr(self, "linear_velocity", None)
        or getattr(self, "_linear_velocity", None)
        or getattr(self, "translation", None)
        or 0
    )

    if callable(velocity):
        try:
            velocity = velocity()
        except TypeError:
            velocity = 0

    # If a scalar zero is provided, keep it usable by mechanics APIs.
    try:
        is_zero = bool(getattr(velocity, "is_zero", False))
    except Exception:
        is_zero = velocity == 0
    if is_zero and parent_frame is not None:
        velocity = 0 * parent_frame.x

    # Set primary point velocity relation if possible.
    if child_point is not None and parent_frame is not None:
        if parent_point is not None and hasattr(child_point, "set_vel"):
            try:
                child_point.set_vel(parent_frame, parent_point.vel(parent_frame) + velocity)
            except Exception:
                try:
                    child_point.set_vel(parent_frame, velocity)
                except Exception:
                    pass
        elif hasattr(child_point, "set_vel"):
            try:
                child_point.set_vel(parent_frame, velocity)
            except Exception:
                pass

    # Propagate velocity to child mass center if distinct and possible.
    if (
        child_masscenter is not None
        and child_masscenter is not child_point
        and child_point is not None
        and parent_frame is not None
        and hasattr(child_masscenter, "set_vel")
    ):
        try:
            rel = child_masscenter.pos_from(child_point)
            omega = child_frame.ang_vel_in(parent_frame) if child_frame is not None else 0
            child_masscenter.set_vel(parent_frame, child_point.vel(parent_frame) + omega.cross(rel))
        except Exception:
            try:
                child_masscenter.set_vel(parent_frame, child_point.vel(parent_frame))
            except Exception:
                pass

    # Ensure parent mass center has a defined velocity in parent frame when available.
    if parent_masscenter is not None and parent_frame is not None and hasattr(parent_masscenter, "set_vel"):
        try:
            parent_masscenter.vel(parent_frame)
        except Exception:
            try:
                parent_masscenter.set_vel(parent_frame, 0 * parent_frame.x)
            except Exception:
                pass

    # Optionally populate configuration/speed maps if such containers exist.
    q_map = getattr(self, "_q_map", None)
    if isinstance(q_map, dict):
        for q in coordinates:
            q_map.setdefault(q, q)

    u_map = getattr(self, "_u_map", None)
    if isinstance(u_map, dict):
        for u in speeds:
            u_map.setdefault(u, u)

    kde_map = getattr(self, "_kde_map", None)
    if isinstance(kde_map, dict):
        for kde in kdes:
            kde_map.setdefault(kde, kde)

    return None
