def to_wsgi_name(cls, header):
    name = str(header).replace("-", "_").upper()
    if name in {"CONTENT_TYPE", "CONTENT_LENGTH"}:
        return name
    if not name.startswith("HTTP_"):
        name = "HTTP_" + name
    return name
