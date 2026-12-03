from django.contrib import admin
from .models import Empleado

# Register your models here.
@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'email', 'telefono')
    search_fields = ('nombre', 'email')
    list_filter = ('nombre',)

admin.site.site_header = "Panel de Administración - Gestión de Empleados"
admin.site.site_title = "Admin Empleados"
admin.site.index_title = "Bienvenido al sistema de gestión"