from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    company = models.CharField(max_length=200, blank=True)
    biometric_enabled = models.BooleanField(default=False)
    theme = models.CharField(max_length=20, default='dark')

    def __str__(self):
        return self.user.username


class Device(models.Model):
    identifier = models.CharField(max_length=200, unique=True)
    name = models.CharField(max_length=200)
    owner = models.ForeignKey(Profile, null=True, blank=True, on_delete=models.SET_NULL)
    battery = models.IntegerField(null=True, blank=True)
    signal_strength = models.IntegerField(null=True, blank=True)
    last_seen = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.name


class Measurement(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    performed_by = models.ForeignKey(Profile, null=True, blank=True, on_delete=models.SET_NULL)
    timestamp = models.DateTimeField(auto_now_add=True)
    parameters = models.JSONField(default=dict)

    def __str__(self):
        return f"Measurement {self.id} @ {self.timestamp}"


class SpectralData(models.Model):
    measurement = models.ForeignKey(Measurement, related_name='spectra', on_delete=models.CASCADE)
    wavelength = models.FloatField()
    intensity = models.FloatField()


class AnalysisResult(models.Model):
    measurement = models.OneToOneField(Measurement, on_delete=models.CASCADE)
    results = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)


class AIModel(models.Model):
    name = models.CharField(max_length=200)
    version = models.CharField(max_length=50, blank=True)
    meta = models.JSONField(default=dict)


class SyncOperation(models.Model):
    performed_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50)
    details = models.JSONField(default=dict)


class CalibrationData(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    data = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
