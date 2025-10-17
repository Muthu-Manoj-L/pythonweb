from django.contrib import admin
from .models import Profile, Device, Measurement, SpectralData, AnalysisResult, AIModel, SyncOperation, CalibrationData

admin.site.register(Profile)
admin.site.register(Device)
admin.site.register(Measurement)
admin.site.register(SpectralData)
admin.site.register(AnalysisResult)
admin.site.register(AIModel)
admin.site.register(SyncOperation)
admin.site.register(CalibrationData)
