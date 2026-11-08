def process_request(self, request):
    from django.contrib.admin.exceptions import DisallowedModelAdminToField
    from django.core.exceptions import FieldDoesNotExist, PermissionDenied
    from django.http import Http404

    term = request.GET.get("term", "")
    app_label = request.GET.get("app_label")
    model_name = request.GET.get("model_name")
    field_name = request.GET.get("field_name")
    to_field_name = request.GET.get("to_field")

    if not app_label or not model_name or not field_name:
        raise PermissionDenied

    try:
        source_model = apps.get_model(app_label, model_name)
    except Exception:
        source_model = None
    if source_model is None:
        raise PermissionDenied

    try:
        source_field = source_model._meta.get_field(field_name)
    except FieldDoesNotExist:
        raise PermissionDenied

    target_model = getattr(source_field.remote_field, "model", None)
    if target_model is None:
        raise PermissionDenied

    model_admin = self.admin_site._registry.get(target_model)
    if model_admin is None:
        raise PermissionDenied

    if not getattr(model_admin, "search_fields", None):
        raise Http404('%s must have search_fields for the autocomplete_view.' % type(model_admin).__qualname__)

    to_field_name = getattr(source_field.remote_field, 'field_name', model_admin.model._meta.pk.name)
    if not model_admin.to_field_allowed(request, to_field_name):
        raise PermissionDenied
    return term, model_admin, source_field, to_field_name
