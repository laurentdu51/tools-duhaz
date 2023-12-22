#!/bin/bash

cd /mnt/projet/

NAME="duhaz_tools"                                  # Name of the application
DJANGODIR=./             # Django project directory
SOCKFILE=gunicorn_docker.sock  # we will communicte using this unix socket
HOST=0.0.0.0:8080
USER=root                                       # the user to run as
GROUP=users	                               # the group to run as
NUM_WORKERS=1                                     # how many worker processes should Gunicorn spawn
DJANGO_SETTINGS_MODULE=duhaz_tools.settings             # which settings file should Django use
DJANGO_WSGI_MODULE=duhaz_tools.wsgi                     # WSGI module name
TIMEOUT=120
echo "Starting $NAME as `whoami`"

# Create the run directory if it doesn't exist
RUNDIR=$(dirname $SOCKFILE)
test -d $RUNDIR || mkdir -p $RUNDIR

# Start your Django Unicorn
# Programs meant to be run under supervisor should not daemonize themselves (do not use --daemon)
exec /usr/local/bin/gunicorn ${DJANGO_WSGI_MODULE}:application \
  --name $NAME \
  --workers $NUM_WORKERS \
  --timeout $TIMEOUT \
  --user=$USER --group=$GROUP \
  --bind $HOST \
  --log-level=debug \
  &

tail -F -n0 /etc/hosts
