pip install virtualenv

python -m venv env

./env/bin/activate

pip3 install django djangorestframework django-cors-header djangorestframework-simplejwt pytz, sqlparse asgiref

django-admin

django-admin startproject django_server

python manage.py migrate

python manage.py migrate api

once we install restframework and cors-header, we've to add them to installed apps into setting.py

add CORS_ALLOWED_ORIGINS list into setting.py

we create api folder using django-admin startapp api

run with python manage.py runserver

