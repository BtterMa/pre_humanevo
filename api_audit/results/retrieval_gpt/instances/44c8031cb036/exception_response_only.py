async def get_response_async(self, request):
    """Asynchronously retrieves a response for a given request. If an Http404 exception occurs during processing, returns a response for that exception asynchronously."""
    from django.http import Http404

    if self._should_handle(request.path):
        try:
            response = self.serve(request)
            if hasattr(response, "__await__"):
                response = await response
            return response
        except Http404 as exc:
            return await sync_to_async(response_for_exception)(request, exc)
    response = super().get_response(request)
    if hasattr(response, "__await__"):
        response = await response
    return response
