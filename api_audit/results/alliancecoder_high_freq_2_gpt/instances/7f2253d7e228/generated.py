def _handle_empty_point(self, geom):
    if geom.geom_type == "Point" and geom.empty:
        if geom.srid is None:
            raise ValueError(
                "Empty point is not representable in WKB. "
                "Set a valid SRID so it can be represented as POINT(NaN NaN)."
            )
        return geom.__class__("POINT (NaN NaN)", srid=geom.srid)
    return geom
