from django.urls import path, include
from rest_framework import routers
from .views import DeviceViewSet, MeasurementViewSet, AnalysisResultViewSet, AIModelViewSet, SyncOperationViewSet, CalibrationDataViewSet, ProfileViewSet, InferenceViewSet
from .auth_views import RegisterView, ProfileView
from .template_views import login_view, register_view, logout_view, dashboard_view, devices_view, device_detail, measurement_detail
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = routers.DefaultRouter()
router.register(r'devices', DeviceViewSet)
router.register(r'measurements', MeasurementViewSet)
router.register(r'analysis', AnalysisResultViewSet)
router.register(r'aimodels', AIModelViewSet)
router.register(r'sync', SyncOperationViewSet)
router.register(r'calibration', CalibrationDataViewSet)
router.register(r'profiles', ProfileViewSet)
router.register(r'infer', InferenceViewSet, basename='infer')

urlpatterns = [
    path('', include(router.urls)),
    path('auth/register/', RegisterView.as_view(), name='auth_register'),
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/profile/', ProfileView.as_view(), name='auth_profile'),
]
