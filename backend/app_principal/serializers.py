from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Producto

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email')

class ProductoSerializer(serializers.ModelSerializer):
    usuario = UserSerializer(read_only=True)
    categoria_display = serializers.CharField(source='get_categoria_display', read_only=True)
    imagen_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Producto
        fields = '__all__'
    
    def get_imagen_url(self, obj):
        if obj.imagen:
            return obj.imagen.url
        return None