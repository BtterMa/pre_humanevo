async def _async_generator(self):
    import asyncio

    def _sync_generator():
        for item in self.generator:
            yield item

    it = _sync_generator()

    while True:
        chunk = await asyncio.to_thread(
            lambda: [next(it) for _ in range(self.chunk_size)]
        )
        if not chunk:
            break
        for item in chunk:
            yield item
