from django.contrib import admin
from .models import Sala, Reservacion

class Administracion_Sala(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad', 'disponible', 'en_mantenimiento')
    list_filter = ('disponible', 'en_mantenimiento')
    search_fields = ('nombre',)
    list_editable = ('disponible', 'en_mantenimiento')
    list_per_page = 10

class Administracion_Reserva(admin.ModelAdmin):
    list_display = ('sala_reservada', 'rut_del_reservante', 'hora_inicio', 'hora_termino')
    list_filter = ('sala_reservada', 'hora_inicio')
    search_fields = ('rut_del_reservante',)

# Register your models here.

admin.site.register(Sala, Administracion_Sala)
admin.site.register(Reservacion, Administracion_Reserva)

