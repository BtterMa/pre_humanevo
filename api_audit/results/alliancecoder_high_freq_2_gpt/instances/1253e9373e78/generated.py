def get_formset_kwargs(self, request, obj, inline, prefix):
    """Retrieve the keyword arguments for a formset based on the request, object, inline, and prefix."""

    kwargs = {
        "instance": obj,
        "prefix": prefix,
        "queryset": inline.get_queryset(request),
    }
    if request.method == "POST":
        kwargs.update(
            {
                "data": request.POST.copy(),
                "files": request.FILES,
                "save_as_new": "_saveasnew" in request.POST,
            }
        )
    return kwargs
