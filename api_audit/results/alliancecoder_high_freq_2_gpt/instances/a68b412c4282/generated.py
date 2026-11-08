async def aiterator(self, chunk_size=2000):
    if chunk_size <= 0:
        raise ValueError("Chunk size must be strictly positive.")
    if self._prefetch_related_lookups:
        raise NotSupportedError(
            "QuerySet.aiterator() after prefetch_related() is not supported."
        )

    queryset = self._chain() if hasattr(self, "_chain") else self._clone()
    queryset._prefetch_related_lookups = ()

    async for item in queryset._iterable_class(queryset, chunked_fetch=True, chunk_size=chunk_size):
        yield item
