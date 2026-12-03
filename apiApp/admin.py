from django.contrib import admin
from .models import Empleado
from .models import Empleado, Repuesto
# Register your models here.
@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'email', 'telefono')
    search_fields = ('nombre', 'email')
    list_filter = ('nombre',)
@admin.register(Repuesto)
class RepuestoAdmin(admin.ModelAdmin):
    list_display = ('sku', 'nombre', 'categoria', 'precio', 'stock')
    list_filter = ('categoria',)
    search_fields = ('sku', 'nombre')

admin.site.site_header = "Panel de Administración - Gestión de Empleados"
admin.site.site_title = "Admin Empleados"
admin.site.index_title = "Bienvenido al sistema de gestión"