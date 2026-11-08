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
        source_model = self.admin_site.get_model_admin_model(app_label, model_name)
    except Exception:
        source_model = None
    if source_model is None:
        raise PermissionDenied

    try:
        source_field = source_model._meta.get_field(field_name)
    except FieldDoesNotExist:
        raise PermissionDenied

    if to_field_name:
        try:
            target_field = source_model._meta.get_field(to_field_name)
        except FieldDoesNotExist:
            raise PermissionDenied
        if not target_field.remote_field or target_field.remote_field.model is None:
            raise PermissionDenied
        if to_field_name != source_field.name:
            raise DisallowedModelAdminToField
    else:
        to_field_name = source_field.name

    target_model = getattr(source_field.remote_field, "model", None)
    if target_model is None:
        raise PermissionDenied

    model_admin = self.admin_site._registry.get(target_model)
    if model_admin is None:
        raise PermissionDenied

    if not getattr(model_admin, "search_fields", None):
        raise Http404("No search_fields configured.")

    return term, model_admin, source_field, to_field_name
