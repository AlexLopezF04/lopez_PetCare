from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import EspecieViewSet, PetCareViewSet

router = DefaultRouter()
router.register(r"especies", EspecieViewSet, basename="especies")
router.register(r"petcare", PetCareViewSet, basename="petcare")

urlpatterns = []
urlpatterns += router.urls