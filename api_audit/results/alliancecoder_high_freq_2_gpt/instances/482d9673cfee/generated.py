def _check_callback(self):
    from django.core.checks import Error
    from django.urls.resolvers import _path

    if self._callback_str and not self._callback_str.startswith(("django.views.", "django.contrib.")):
        if not callable(self.callback):
            return [Error(
                "Your URL pattern %s has an invalid view, pass %s instead of %s."
                % (
                    self.pattern.describe(),
                    self.callback.__class__.__name__,
                    self.callback,
                ),
                id="urls.E008",
            )]
        if not self.name and self._callback_str == "django.views.generic.base.RedirectView":
            return [Error(
                "Your URL pattern %s uses RedirectView without a name. "
                "This means it cannot be reversed."
                % self.pattern.describe(),
                id="urls.E009",
            )]
    elif not callable(self.callback):
        return [Error(
            "Your URL pattern %s has an invalid view, pass %s instead of %s."
            % (
                self.pattern.describe(),
                self.callback.__class__.__name__,
                self.callback,
            ),
            id="urls.E008",
        )]

    if isinstance(self.pattern, _path) and not self._is_endpoint and self.pattern._route.endswith("$"):
        return [Error(
            "Your URL pattern {} uses include with a route ending with a '$'. "
            "Remove the dollar from the route to avoid problems including URLs."
            .format(self.pattern.describe()),
            id="urls.W001",
        )]

    return []
