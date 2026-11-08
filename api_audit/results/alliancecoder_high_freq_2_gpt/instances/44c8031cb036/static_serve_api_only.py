async def get_response_async(self, request):
    try:
        response = await sync_to_async(self.serve)(request)
    except Http404 as exc:
        response = await self.get_response_for_exception_async(request, exc)
    return response
