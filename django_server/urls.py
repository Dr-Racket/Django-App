from django.contrib import admin
from django.urls import path
from django.urls import include
# from .api import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('users.url')),
    path('api/', include('api.urls')),
]
