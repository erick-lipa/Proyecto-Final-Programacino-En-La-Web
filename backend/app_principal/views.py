from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Producto
from .serializers import ProductoSerializer, UserSerializer

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email')
    
    if User.objects.filter(username=username).exists():
        return Response({'error': 'Usuario ya existe'}, status=status.HTTP_400_BAD_REQUEST)
    
    user = User.objects.create_user(username=username, password=password, email=email)
    serializer = UserSerializer(user)
    return Response(serializer.data, status=status.HTTP_201_CREATED)

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password)
    if user:
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'user': UserSerializer(user).data
        })
    return Response({'error': 'Credenciales inválidas'}, status=status.HTTP_400_BAD_REQUEST)

class ProductoListCreateView(generics.ListCreateAPIView):
    serializer_class = ProductoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        # TODOS pueden ver TODOS los productos
        return Producto.objects.all().order_by('-fecha_creacion')
    
    def perform_create(self, serializer):
        # Al crear, se asigna el usuario actual como dueño
        serializer.save(usuario=self.request.user)

class ProductoDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProductoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        # TODOS pueden ver TODOS los productos
        return Producto.objects.all()
    
    def perform_update(self, serializer):
        # Solo el dueño puede editar
        if serializer.instance.usuario == self.request.user:
            serializer.save()
        else:
            raise permissions.PermissionDenied("No tienes permiso para editar este producto")
    
    def perform_destroy(self, instance):
        # Solo el dueño puede eliminar
        if instance.usuario == self.request.user:
            instance.delete()
        else:
            raise permissions.PermissionDenied("No tienes permiso para eliminar este producto")