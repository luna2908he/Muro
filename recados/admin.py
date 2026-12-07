from django.contrib import admin

from .models import Recado


@admin.register(Recado)
class RecadoAdmin(admin.ModelAdmin):
    list_display = ("autor", "texto", "creado_en")
    search_fields = ("autor", "texto")