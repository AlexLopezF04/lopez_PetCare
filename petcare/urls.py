from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import MarcaViewSet, VehiculoViewSet

router = DefaultRouter()
router.register(r"marcas", MarcaViewSet, basename="marcas")
router.register(r"petcare", VehiculoViewSet, basename="petcare")

urlpatterns = []
urlpatterns += router.urls