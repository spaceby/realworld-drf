#!/bin/sh

set -e

python manage.py collectstatic --noinput
python manage.py migrate --noinput
gunicorn config.wsgi:application --bind 0.0.0.0:8000  --access-logfile - --error-logfile -

exec "$@"
