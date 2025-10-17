from rest_framework import viewsets
from .models import Device, Measurement, AnalysisResult
from .serializers import DeviceSerializer, MeasurementSerializer, AnalysisResultSerializer


class DeviceViewSet(viewsets.ModelViewSet):
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer


class MeasurementViewSet(viewsets.ModelViewSet):
    queryset = Measurement.objects.all()
    serializer_class = MeasurementSerializer


class AnalysisResultViewSet(viewsets.ModelViewSet):
    queryset = AnalysisResult.objects.all()
    serializer_class = AnalysisResultSerializer


from rest_framework.decorators import action
from rest_framework import status
from rest_framework.response import Response
from .serializers import AIModelSerializer, SyncOperationSerializer, CalibrationDataSerializer, ProfileSerializerSimple
from .models import AIModel, SyncOperation, CalibrationData, Profile


class AIModelViewSet(viewsets.ModelViewSet):
    queryset = AIModel.objects.all()
    serializer_class = AIModelSerializer


class SyncOperationViewSet(viewsets.ModelViewSet):
    queryset = SyncOperation.objects.all()
    serializer_class = SyncOperationSerializer


class CalibrationDataViewSet(viewsets.ModelViewSet):
    queryset = CalibrationData.objects.all()
    serializer_class = CalibrationDataSerializer


class ProfileViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializerSimple


class InferenceViewSet(viewsets.ViewSet):
    """
    Run a placeholder ML inference on a measurement and create an AnalysisResult.
    POST /api/infer/ with JSON { "measurement_id": <id> }
    """

    permission_classes = []

    def create(self, request):
        measurement_id = request.data.get('measurement_id')
        try:
            measurement = Measurement.objects.get(id=measurement_id)
        except Measurement.DoesNotExist:
            return Response({'detail': 'measurement not found'}, status=status.HTTP_404_NOT_FOUND)

        # Placeholder analysis: compute basic stats from spectral data
        spectra = measurement.spectra.all()
        if not spectra:
            return Response({'detail': 'no spectra for measurement'}, status=status.HTTP_400_BAD_REQUEST)

        intensities = [s.intensity for s in spectra]
        result = {
            'min_intensity': min(intensities),
            'max_intensity': max(intensities),
            'avg_intensity': sum(intensities) / len(intensities),
            'n_points': len(intensities),
        }

        analysis = AnalysisResult.objects.create(measurement=measurement, results=result)
        serializer = AnalysisResultSerializer(analysis)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
