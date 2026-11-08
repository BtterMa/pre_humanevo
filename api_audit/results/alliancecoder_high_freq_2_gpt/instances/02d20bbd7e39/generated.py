def Migration(cls):
    """Lazy load to avoid AppRegistryNotReady if installed apps import MigrationRecorder."""
    from django.db import migrations

    class Migration(migrations.Migration):
        initial = True

        def __new__(cls_, *args, **kwargs):
            return cls

        app = 'migrations'
        name = 'Migration'
        applied = None

        class Meta:
            app_label = 'migrations'
            db_table = 'django_migrations'

    return Migration
