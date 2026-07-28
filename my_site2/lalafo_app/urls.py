from rest_framework import routers
from .views import CategoryViewSet, ProductViewSet
from django.urls import path, include



router = routers.DefaultRouter()

router.register(r'Category', CategoryViewSet)
router.register(r'Product', ProductViewSet)

urlpatterns = [
    path('', include(router.urls))
]