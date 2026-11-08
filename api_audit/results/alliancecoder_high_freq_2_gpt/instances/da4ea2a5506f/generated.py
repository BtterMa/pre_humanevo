async def _async_generator(self):
    chunk_size = getattr(self, "chunk_size", 1) or 1
    sync_generator = self._generator()

    while True:
        def _get_chunk():
            chunk = []
            for _ in range(chunk_size):
                try:
                    chunk.append(next(sync_generator))
                except StopIteration:
                    break
            return chunk

        chunk = await asyncio.to_thread(_get_chunk)
        if not chunk:
            break

        for item in chunk:
            yield item
