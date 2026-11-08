def to_wsgi_name(cls, header):
    header = header.replace("-", "_").upper()
    if header not in cls.UNPREFIXED_HEADERS and not header.startswith("HTTP_"):
        header = "HTTP_" + header
    return header
