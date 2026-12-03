from django.urls import path
from . import views

app_name = "trabajadores"

urlpatterns = [
    # rutas HTML
    path('', views.index, name="agregar"),
    path('empleados/', views.listar_empleados, name='empleados'),
    path('actualizarEmpleado/<int:id>', views.editar_empleado, name="editar"),
    path('eliminarEmpleado/<int:id>', views.eliminar_empleado, name='eliminar'),
    path('catalogo/', views.catalogo, name='catalogo'),
    path('catalogo/demo/', views.cargar_demo_repuestos, name='cargar_demo'),
    path('catalogo/stock/<int:id>/<str:accion>/', views.ajustar_stock, name='ajustar_stock'),
    path('catalogo/eliminar/<int:id>/', views.eliminar_repuesto, name='eliminar_repuesto'),

    # rutas API
    path('api/trabajadores/', views.lista_empleados),
    path('api/trabajadores/<int:pk>', views.detalle_empleado),
]

