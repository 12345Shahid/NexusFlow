from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MakanViewSet, ProjektoViewSet, KaamViewSet

# Router chikichiki
router = DefaultRouter()
router.register(r'makans', MakanViewSet)
router.register(r'projektos', ProjektoViewSet)
router.register(r'kaams', KaamViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
