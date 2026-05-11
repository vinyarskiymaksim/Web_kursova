#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

# --- ПАТЧ ДЛЯ СУМІСНОСТІ З СТАРОЮ БАЗОЮ (MariaDB) ---
try:
    from django.db.backends.base.base import BaseDatabaseWrapper
    BaseDatabaseWrapper.check_database_version_supported = lambda self: None

    from django.db.backends.mysql.features import DatabaseFeatures
    # Забороняємо використовувати RETURNING, бо MariaDB 10.4 його не знає
    DatabaseFeatures.can_return_columns_from_insert = property(lambda self: False)
except ImportError:
    pass
# ---------------------------------------------------

def main():
    """Run administrative tasks."""
    # УВАГА: Використовуємо назву папки налаштувань Максима
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookclub.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()