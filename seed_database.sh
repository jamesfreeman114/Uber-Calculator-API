#!/bin/bash

rm db.sqlite3
rm -rf ./uberapi/migrations
python3 manage.py migrate
python3 manage.py makemigrations uberapi
python3 manage.py migrate uberapi
python3 manage.py loaddata users
python3 manage.py loaddata tokens
python3 manage.py loaddata logs

