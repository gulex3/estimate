from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ForecastViewSet, PredictionView

router = DefaultRouter()
router.register(r'forecasts', ForecastViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('prediction/', PredictionView.as_view(), name='prediction'),
]
