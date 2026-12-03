from django.urls import path
from . import views

app_name = "trabajadores"

urlpatterns = [
    # rutas HTML
    path('', views.index, name="agregar"),
    path('empleados/', views.listar_empleados, name='empleados'),
    path('actualizarEmpleado/<int:id>', views.editar_empleado, name="editar"),
    path('eliminarEmpleado/<int:id>', views.eliminar_empleado, name='eliminar'),

    # rutas API
    path('api/trabajadores/', views.lista_empleados),
    path('api/trabajadores/<int:pk>', views.detalle_empleado),
]

