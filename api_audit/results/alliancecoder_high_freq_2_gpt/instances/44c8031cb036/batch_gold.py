async def get_response_async(self, request):
    try:
        return await sync_to_async(self.serve)(request)
    except Http404 as e:
        return await sync_to_async(response_for_exception)(request, e)
