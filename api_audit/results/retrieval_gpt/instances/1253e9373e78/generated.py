def get_formset_kwargs(self, request, obj, inline, prefix):
    """Retrieve the keyword arguments for a formset based on the request, object, inline, and prefix."""
    return {
        "instance": obj,
        "prefix": prefix,
        "queryset": inline.get_queryset(request),
        **(
            {
                "data": request.POST.copy(),
                "files": request.FILES,
                "save_as_new": "_saveasnew" in request.POST,
            }
            if request.method == "POST"
            else {}
        ),
    }
