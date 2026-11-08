async def asend_robust(self, sender, **named):
    import asyncio

    if not self.receivers or self.sender_receivers_cache.get(sender) is NO_RECEIVERS:
        return []

    live_receivers = self._live_receivers(sender)
    sync_receivers = []
    async_receivers = []

    for receiver in live_receivers:
        if asyncio.iscoroutinefunction(receiver):
            async_receivers.append(receiver)
        else:
            sync_receivers.append(receiver)

    responses = []

    if sync_receivers:
        try:
            sync_results = await sync_to_async(
                lambda: [
                    (receiver, receiver(signal=self, sender=sender, **named))
                    for receiver in sync_receivers
                ]
            )()
        except Exception as err:
            for receiver in sync_receivers:
                try:
                    response = receiver(signal=self, sender=sender, **named)
                except Exception as exc:
                    responses.append((receiver, exc))
                else:
                    responses.append((receiver, response))
        else:
            responses.extend(sync_results)

    if async_receivers:
        async def _call(receiver):
            try:
                return (receiver, await receiver(signal=self, sender=sender, **named))
            except Exception as err:
                return (receiver, err)

        async_results = await asyncio.gather(*[_call(receiver) for receiver in async_receivers])
        responses.extend(async_results)

    return responses
