#!/bin/sh
cd /mnt/projet
python manage.py migrate --noinput
python manage.py collectstatic --noinput --clear
exec gunicorn duhaz_tools.wsgi:application \
  --name duhaz_tools \
  --workers 2 \
  --timeout 120 \
  --bind 0.0.0.0:8080 \
  --log-level=info
