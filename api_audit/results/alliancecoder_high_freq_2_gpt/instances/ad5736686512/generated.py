def set_many(self, data, timeout):
    """
    Execute a batch set operation with optional timeouts for each key.
    """
    if not data:
        return

    if timeout is None:
        self._client.mset(data)
    else:
        pipeline = self._client.pipeline()
        for key, value in data.items():
            pipeline.setex(key, int(timeout), value)
        pipeline.execute()
