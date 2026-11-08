async def get_response_async(self, request):
    try:
        response = await sync_to_async(self.serve)(request)
    except Http404 as exc:
        response = await sync_to_async(response_for_exception)(request, exc)
    return response
