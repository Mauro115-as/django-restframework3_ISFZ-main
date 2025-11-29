"""
TAREA 4 - EJERCICIO EXTRA:
Vista de API que lista los comics que están en el carrito de compras 
Y que son favoritos de un determinado usuario.
"""

from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination

from e_commerce.models import Comic, WishList
from e_commerce.api.serializers import ComicSerializer


# Clase de paginación personalizada (PLUS de la tarea)
class UserFavCartComicsPagination(PageNumberPagination):
    """
    Paginación personalizada para la lista de comics favoritos en carrito
    """
    page_size = 5  # 5 resultados por página
    page_size_query_param = 'page_size'
    max_page_size = 20


class UserFavCartComicsAPIView(ListAPIView):
    """
    Vista de API que lista ÚNICAMENTE los comics que:
    - Están en el carrito de compras (cart=True)
    - Son favoritos (favorite=True)
    - De un determinado usuario (pasado por parámetro pk)
    
    Endpoints:
    GET /e-commerce/api/user/<int:pk>/fav-cart-comics/
    
    Ejemplos:
    - /e-commerce/api/user/1/fav-cart-comics/
    - /e-commerce/api/user/1/fav-cart-comics/?page=1
    - /e-commerce/api/user/1/fav-cart-comics/?page=2&page_size=10
    
    Requiere autenticación.
    Incluye paginación (PLUS).
    """
    serializer_class = ComicSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = UserFavCartComicsPagination  # PLUS: Paginado
    
    def get_queryset(self):
        """
        Sobrescribimos get_queryset para filtrar los comics según:
        1. El usuario específico (pk desde la URL)
        2. Que sean favoritos (favorite=True)
        3. Que estén en el carrito (cart=True)
        """
        # Obtenemos el pk del usuario desde los parámetros de la URL
        user_pk = self.kwargs.get('pk')
        
        # Filtramos la WishList para obtener los IDs de los comics
        # que cumplen las condiciones
        wish_list_comics = WishList.objects.filter(
            user__id=user_pk,
            favorite=True,
            cart=True
        ).values_list('comic', flat=True)
        
        # Retornamos los comics que están en esa lista
        return Comic.objects.filter(pk__in=wish_list_comics)


# ============================================
# ALTERNATIVA: Usando RetrieveAPIView
# ============================================
"""
from rest_framework.generics import RetrieveAPIView
from rest_framework.response import Response
from rest_framework import status

class UserFavCartComicsRetrieveAPIView(RetrieveAPIView):
    serializer_class = ComicSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = UserFavCartComicsPagination
    
    def retrieve(self, request, *args, **kwargs):
        user_pk = self.kwargs.get('pk')
        
        wish_list_comics = WishList.objects.filter(
            user__id=user_pk,
            favorite=True,
            cart=True
        ).values_list('comic', flat=True)
        
        comics = Comic.objects.filter(pk__in=wish_list_comics)
        
        # Aplicamos paginación manualmente
        page = self.paginate_queryset(comics)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(comics, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
"""


# ============================================
# ALTERNATIVA: Usando función con decorador @api_view
# ============================================
"""
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_fav_cart_comics(request, pk):
    '''
    Vista de API basada en función que lista los comics
    que están en el carrito y son favoritos de un usuario.
    
    GET /e-commerce/api/user/<int:pk>/fav-cart-comics-fn/
    '''
    # Filtramos los comics según las condiciones
    wish_list_comics = WishList.objects.filter(
        user__id=pk,
        favorite=True,
        cart=True
    ).values_list('comic', flat=True)
    
    comics = Comic.objects.filter(pk__in=wish_list_comics)
    
    # Serializamos los resultados
    serializer = ComicSerializer(comics, many=True)
    
    return Response(
        data=serializer.data,
        status=status.HTTP_200_OK
    )
"""