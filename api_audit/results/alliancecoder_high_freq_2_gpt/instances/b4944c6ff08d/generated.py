def conditional_expression_supported_in_where_clause(self, expression):
    from django.db.models import Exists
    from django.db.models.lookups import Lookup

    return isinstance(expression, (Exists, Lookup))
