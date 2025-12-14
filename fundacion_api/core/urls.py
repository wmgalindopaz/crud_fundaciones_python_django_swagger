from rest_framework.routers import DefaultRouter
from .views import FundacionViewSet

router = DefaultRouter()
router.register(r'fundaciones', FundacionViewSet, basename='fundacion')

urlpatterns = router.urls