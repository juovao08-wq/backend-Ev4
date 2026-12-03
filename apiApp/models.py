from django.db import models

# Create your models here.
class Empleado(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.nombre} ({self.email})"
class Repuesto(models.Model):
    CATEGORIAS = [
        ('Motor', 'Motor'),
        ('Frenos', 'Frenos'),
        ('Suspensión', 'Suspensión'),
        ('Eléctrico', 'Eléctrico'),
    ]

    sku = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=30, choices=CATEGORIAS, default='Motor')
    precio = models.PositiveIntegerField()
    stock = models.PositiveIntegerField(default=0)
    descripcion = models.TextField(blank=True)

    def get_icono(self):
        iconos = {
            'Motor': 'bi-droplet-half',
            'Frenos': 'bi-disc',
            'Suspensión': 'bi-sliders2-vertical',
            'Eléctrico': 'bi-battery-charging',
        }
        return iconos.get(self.categoria, 'bi-box-seam')

    def __str__(self):
        return f"{self.sku} - {self.nombre}"