async def aiterator(self, chunk_size=2000):
    """
    An asynchronous iterator over the results from applying this QuerySet
    to the database.
    """
    if self._prefetch_related_lookups:
        raise NotSupportedError(
            "Using QuerySet.aiterator() after prefetch_related() is not supported."
        )
    if chunk_size <= 0:
        raise ValueError("Chunk size must be strictly positive.")
    use_chunked_fetch = not connections[self.db].settings_dict.get(
        "DISABLE_SERVER_SIDE_CURSORS"
    )
    async for item in self._iterable_class(
        self, chunked_fetch=use_chunked_fetch, chunk_size=chunk_size
    ):
        yield item
