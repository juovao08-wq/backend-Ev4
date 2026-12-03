from apiApp.models import Empleado
from django.shortcuts import render,redirect
from . import forms

def index(request):
    form =forms.EmpleadoForm()
    if request.method=='POST':
        form=forms.EmpleadoForm(request.POST)
        if form.is_valid():
            print("Formulario OK")
            print("Nombre: ",form.cleaned_data['nombre'])
            #ver información procesada desde el form
            form.save()
            return listar_empleados(request)
    data={'form':form}
    return render(request,'apiApp/index.html',data)

def listar_empleados(request):
    empleados = Empleado.objects.all()
    data={'empleados':empleados}
    return render(request,'apiApp/empleados.html',data)

def editar_empleado(request, id):
    empleado = Empleado.objects.get(id=id)  # Buscar el registro a editar
    form = forms.EmpleadoForm(instance=empleado)
    if request.method == 'POST':
        form = forms.EmpleadoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()  # Aquí actualiza el registro en lugar de crear uno nuevo
        return listar_empleados(request)#redirect('employee_list')
    else:
        data = {'form':form}
        return render(request, 'apiApp/index.html', data)

def eliminar_empleado(request,id):
    empleado=Empleado.objects.get(id=id)
    empleado.delete()
    return redirect('trabajadores:empleados')

from .serializers import EmpleadoSerializer
from .models import Empleado
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Empleado, Repuesto

@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def lista_empleados(request):
    if request.method == 'GET':  # Listar todos los registros
        empleados = Empleado.objects.all()
        serializer = EmpleadoSerializer(empleados, many=True)
        return Response(serializer.data)

    if request.method == 'POST':  # Agregar un registro, crear
        serializer = EmpleadoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])
@permission_classes([IsAuthenticated])
def detalle_empleado(request, pk):
    try:
        empleado = Empleado.objects.get(pk=pk)
    except Empleado.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = EmpleadoSerializer(empleado)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = EmpleadoSerializer(empleado, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        empleado.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
def catalogo(request):
    if request.method == 'POST':
        sku = request.POST.get('sku', '').strip().upper()
        nombre = request.POST.get('nombre', '').strip()
        categoria = request.POST.get('categoria', 'Motor')
        precio = request.POST.get('precio', 0)
        stock = request.POST.get('stock', 0)
        descripcion = request.POST.get('descripcion', '').strip()

        if Repuesto.objects.filter(sku=sku).exists():
            messages.warning(request, f'Ya existe un repuesto con el SKU {sku}.')
        else:
            Repuesto.objects.create(
                sku=sku,
                nombre=nombre,
                categoria=categoria,
                precio=int(precio),
                stock=int(stock),
                descripcion=descripcion,
            )
            messages.success(request, f'Repuesto "{nombre}" guardado en MySQL.')
        return redirect('trabajadores:catalogo')

    contexto = {
        'repuestos': Repuesto.objects.all().order_by('id'),
        'total_empleados': Empleado.objects.count(),
    }
    return render(request, 'apiApp/catalogo.html', contexto)


def ajustar_stock(request, id, accion):
    repuesto = get_object_or_404(Repuesto, id=id)
    if accion == 'sumar':
        repuesto.stock += 1
        repuesto.save()
    elif accion == 'restar' and repuesto.stock > 0:
        repuesto.stock -= 1
        repuesto.save()
    return redirect('trabajadores:catalogo')


def eliminar_repuesto(request, id):
    repuesto = get_object_or_404(Repuesto, id=id)
    nombre = repuesto.nombre
    repuesto.delete()
    messages.info(request, f'Repuesto "{nombre}" eliminado del inventario.')
    return redirect('trabajadores:catalogo')


def cargar_demo_repuestos(request):
    datos_iniciales = [
        ('REP-001', 'Filtro de Aceite Bosch', 'Motor', 12990, 24, 'Compatible con motores bencineros 1.4 a 2.0L.'),
        ('REP-002', 'Juego Pastillas de Freno Cerámicas', 'Frenos', 34500, 12, 'Eje delantero. Bajo nivel de polvo y frenado silencioso.'),
        ('REP-003', 'Batería 12V 60Ah Libre Mantención', 'Eléctrico', 79990, 5, 'Arranque en frío de alto rendimiento con garantía de 12 meses.'),
        ('REP-004', 'Amortiguador Gas Presurizado', 'Suspensión', 48900, 8, 'Mayor estabilidad en curvas y absorción de impactos.'),
        ('REP-005', 'Kit de Bujías Iridio (x4)', 'Motor', 29990, 18, 'Mejora la eficiencia de combustión y vida útil del encendido.'),
        ('REP-006', 'Disco de Freno Ventilado', 'Frenos', 42000, 3, 'Acero de alta disipación térmica para evitar deformaciones.'),
    ]
    for sku, nombre, cat, precio, stock, desc in datos_iniciales:
        Repuesto.objects.get_or_create(
            sku=sku,
            defaults={
                'nombre': nombre,
                'categoria': cat,
                'precio': precio,
                'stock': stock,
                'descripcion': desc,
            }
        )
    messages.success(request, 'Se cargaron los repuestos iniciales en la base de datos.')
    return redirect('trabajadores:catalogo')