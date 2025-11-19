from django.db import models
from django.contrib.auth.models import User

class Producto(models.Model):
    CATEGORIAS = [
        ('motor', 'Motor'),
        ('frenos', 'Frenos'),
        ('transmision', 'Transmisión'),
        ('electricidad', 'Electricidad'),
        ('suspension', 'Suspensión'),
        ('escape', 'Sistema de Escape'),
        ('carroceria', 'Carrocería'),
        ('accesorios', 'Accesorios'),
    ]
    
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, default='accesorios')
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='productos')
    
    def __str__(self):
        return self.nombre