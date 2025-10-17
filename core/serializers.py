from rest_framework import serializers
from .models import Device, Measurement, SpectralData, AnalysisResult


class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = '__all__'


class SpectralDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpectralData
        fields = '__all__'


class MeasurementSerializer(serializers.ModelSerializer):
    spectra = SpectralDataSerializer(many=True, read_only=True)

    class Meta:
        model = Measurement
        fields = ['id', 'device', 'performed_by', 'timestamp', 'parameters', 'spectra']


class AnalysisResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisResult
        fields = '__all__'


from .models import AIModel, SyncOperation, CalibrationData, Profile


class AIModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIModel
        fields = '__all__'


class SyncOperationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SyncOperation
        fields = '__all__'


class CalibrationDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = CalibrationData
        fields = '__all__'


class ProfileSerializerSimple(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'company', 'biometric_enabled', 'theme']
