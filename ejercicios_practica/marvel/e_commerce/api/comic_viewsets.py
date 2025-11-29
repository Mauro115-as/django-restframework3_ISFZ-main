from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action

# Librería para manejar filtrado:
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from e_commerce.models import Comic
from .serializers import ComicSerializer


# ============================================
# TAREA 1: Vista GenericViewSet para CRUD de Comic
# ============================================
class ComicCRUDViewSet(viewsets.GenericViewSet):
    """
    Vista de API basada en GenericViewSet que permite realizar un CRUD completo
    del modelo Comic.
    - Requiere autenticación para todas las acciones
    - Todas las acciones pasan por el serializador ComicSerializer
    - No muestra el campo 'description' al listar objetos
    """
    permission_classes = [IsAuthenticated]
    serializer_class = ComicSerializer
    queryset = Comic.objects.all()

    def list(self, request):
        """
        GET - Lista todos los comics
        """
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def create(self, request):
        """
        POST - Crea un nuevo comic
        """
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            data=serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def retrieve(self, request, pk=None):
        """
        GET - Obtiene el detalle de un comic específico
        """
        comic = get_object_or_404(self.queryset, pk=pk)
        serializer = self.get_serializer(comic, many=False)
        return Response(
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, pk=None):
        """
        PUT - Actualiza completamente un comic
        """
        comic = get_object_or_404(self.queryset, pk=pk)
        serializer = self.get_serializer(
            instance=comic,
            data=request.data
        )
        if serializer.is_valid():
            serializer.save()
            return Response(
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return Response(
            data=serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def partial_update(self, request, pk=None):
        """
        PATCH - Actualiza parcialmente un comic
        """
        comic = get_object_or_404(self.queryset, pk=pk)
        serializer = self.get_serializer(
            instance=comic,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return Response(
            data=serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def destroy(self, request, pk=None):
        """
        DELETE - Elimina un comic
        """
        comic = get_object_or_404(self.queryset, pk=pk)
        comic.delete()
        return Response(
            data={'message': 'Comic eliminado exitosamente'},
            status=status.HTTP_204_NO_CONTENT
        )


# ============================================
# TAREA 2: Vista ModelViewSet para listar Comics con filtrado
# ============================================
class ComicListFilterViewSet(viewsets.ModelViewSet):
    """
    Vista de API basada en ModelViewSet que permite ÚNICAMENTE listar comics.
    
    Características:
    - Filtrado por: title, marvel_id, stock_qty >= 5
    - Búsqueda por: title (case insensitive)
    - Ordenamiento por: marvel_id (desc), title (alfabético)
    - Requiere autenticación
    """
    permission_classes = [IsAuthenticated]
    serializer_class = ComicSerializer
    queryset = Comic.objects.all()
    
    # Permite ÚNICAMENTE el método GET
    http_method_names = ['get']
    
    # Configuración de filtrado
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    # Campos para filtrado exacto y por condiciones
    filterset_fields = {
        'title': ['exact', 'icontains'],
        'marvel_id': ['exact'],
        'stock_qty': ['gte', 'lte']  # Greater than or equal (>=)
    }
    
    # Campos para búsqueda (case insensitive por defecto con icontains)
    search_fields = ['title']
    
    # Campos para ordenamiento
    ordering_fields = ['marvel_id', 'title']
    ordering = ['-marvel_id']  # Orden por defecto: marvel_id descendente