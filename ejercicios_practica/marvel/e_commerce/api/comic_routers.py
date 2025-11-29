from rest_framework.routers import DefaultRouter

from .comic_viewsets import (
    ComicCRUDViewSet,
    ComicListFilterViewSet
)

# Creamos una instancia del router
router = DefaultRouter()

# ============================================
# REGISTRO DE ENDPOINTS
# ============================================

# TAREA 1: Endpoint para CRUD de Comics con GenericViewSet
router.register(
    r'comics/crud',
    ComicCRUDViewSet,
    basename='comics-crud'
)

# TAREA 2: Endpoint para listar y filtrar Comics
router.register(
    r'comics/list-filter',
    ComicListFilterViewSet,
    basename='comics-list-filter'
)

# URLs que se generarán automáticamente:
# 
# Para ComicCRUDViewSet (comics/crud/):
# - GET    /e-commerce/api/comics/crud/           -> list
# - POST   /e-commerce/api/comics/crud/           -> create
# - GET    /e-commerce/api/comics/crud/{id}/      -> retrieve
# - PUT    /e-commerce/api/comics/crud/{id}/      -> update
# - PATCH  /e-commerce/api/comics/crud/{id}/      -> partial_update
# - DELETE /e-commerce/api/comics/crud/{id}/      -> destroy
#
# Para ComicListFilterViewSet (comics/list-filter/):
# - GET    /e-commerce/api/comics/list-filter/    -> list (con filtrado, búsqueda y ordenamiento)
# - GET    /e-commerce/api/comics/list-filter/{id}/ -> retrieve
#
# Ejemplos de uso de filtros en URL:
# - /e-commerce/api/comics/list-filter/?title=Spider
# - /e-commerce/api/comics/list-filter/?marvel_id=1
# - /e-commerce/api/comics/list-filter/?stock_qty__gte=5
# - /e-commerce/api/comics/list-filter/?search=avengers
# - /e-commerce/api/comics/list-filter/?ordering=-marvel_id
# - /e-commerce/api/comics/list-filter/?ordering=title

urlpatterns = router.urls