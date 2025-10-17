from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from core.template_views import (login_view, register_view, logout_view, dashboard_view, 
                                  devices_view, device_detail, measurement_detail, settings_view,
                                  settings_toggle_biometric, measurement_new, calibration_view,
                                  sensor_measurement_view)

urlpatterns = [
    path('', RedirectView.as_view(url='/login/', permanent=False), name='root'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('devices/', devices_view, name='devices'),
    path('devices/<int:pk>/', device_detail, name='device_detail'),
    path('measurement/<int:pk>/', measurement_detail, name='measurement_detail'),
    path('measurement/new/', measurement_new, name='measurement_new'),
    path('sensor-measurement/', sensor_measurement_view, name='sensor_measurement'),
    path('settings/', settings_view, name='settings'),
    path('settings/toggle-biometric/', settings_toggle_biometric, name='settings_toggle_biometric'),
    path('calibration/', calibration_view, name='calibration'),
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),
]
