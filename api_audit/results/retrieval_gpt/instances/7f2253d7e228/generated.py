def _handle_empty_point(self, geom):
    """Handle empty points by replacing them with POINT(NaN NaN) for PostGIS or raising a ValueError if the SRID is not specified."""
    if geom is None:
        return None
    if getattr(geom, "empty", False) and getattr(geom, "geom_type", "").upper() == "POINT":
        if not getattr(geom, "srid", None):
            raise ValueError("Empty points are not representable without an SRID.")
        try:
            from django.contrib.gis.geos import Point
            return Point(float("nan"), float("nan"), srid=geom.srid)
        except Exception:
            raise ValueError("Empty points are not representable in WKB format.")
    return geom
