
from django.contrib import admin
from django.urls import path

from recados.views import muro_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", muro_view, name="muro"),
]