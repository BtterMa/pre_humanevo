async def asend_robust(self, sender, **named):
    """
    Send signal from sender to all connected receivers catching errors.

    Group synchronous receivers and call them using sync_to_async(). Group
    asynchronous receivers and execute them concurrently with asyncio.gather().

    Return a list of tuple pairs [(receiver, response), ... ].
    """
    if (
        not self.receivers
        or self.sender_receivers_cache.get(sender) is NO_RECEIVERS
    ):
        return []

    responses = []
    sync_receivers, async_receivers = self._live_receivers(sender)

    if sync_receivers:
        @sync_to_async
        def sync_send():
            sync_responses = []
            for receiver in sync_receivers:
                try:
                    response = receiver(signal=self, sender=sender, **named)
                except Exception as err:
                    sync_responses.append((receiver, err))
                else:
                    sync_responses.append((receiver, response))
            return sync_responses

        responses.extend(await sync_send())

    if async_receivers:
        async def asend_receiver(receiver):
            try:
                response = await receiver(signal=self, sender=sender, **named)
            except Exception as err:
                return (receiver, err)
            return (receiver, response)

        responses.extend(
            await asyncio.gather(
                *(asend_receiver(receiver) for receiver in async_receivers)
            )
        )

    return responses
