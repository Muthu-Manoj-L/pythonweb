from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from .models import Device, Measurement, Profile, CalibrationData
from django import forms


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['company', 'theme']


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)  # Create profile for new user
            auth_login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'core/register.html', {'form': form})


def logout_view(request):
    auth_logout(request)
    return redirect('login')


@login_required
def dashboard_view(request):
    from django.utils import timezone
    from datetime import timedelta
    
    devices = Device.objects.all()[:4]  # Show first 4 devices
    device_count = Device.objects.count()
    measurement_count = Measurement.objects.count()
    online_devices = Device.objects.filter(last_seen__gte=timezone.now() - timedelta(hours=1)).count()
    
    # Recent measurements (today)
    today = timezone.now().date()
    recent_measurements = Measurement.objects.filter(timestamp__date=today).count()
    recent_activity = Measurement.objects.select_related('device').order_by('-timestamp')[:5]
    
    context = {
        'devices': devices,
        'device_count': device_count,
        'measurement_count': measurement_count,
        'online_devices': online_devices,
        'recent_measurements': recent_measurements,
        'recent_activity': recent_activity,
    }
    return render(request, 'core/dashboard.html', context)


@login_required
def devices_view(request):
    devices = Device.objects.all()
    return render(request, 'core/devices.html', {'devices': devices})


@login_required
def device_detail(request, pk):
    device = get_object_or_404(Device, pk=pk)
    measurements = Measurement.objects.filter(device=device)
    return render(request, 'core/devices.html', {'devices': [device], 'measurements': measurements})


@login_required
def measurement_detail(request, pk):
    measurement = get_object_or_404(Measurement, pk=pk)
    return render(request, 'core/measurement.html', {'measurement': measurement})


@login_required
def settings_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('settings')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'core/settings.html', {'form': form, 'profile': profile})


@login_required
def settings_toggle_biometric(request):
    if request.method == 'POST':
        profile, _ = Profile.objects.get_or_create(user=request.user)
        profile.biometric_enabled = not profile.biometric_enabled
        profile.save()
    return redirect('settings')


@login_required
def measurement_new(request):
    devices = Device.objects.all()
    if request.method == 'POST':
        device_id = request.POST.get('device')
        parameters = request.POST.getlist('parameters')
        device = get_object_or_404(Device, pk=device_id)
        
        # Create measurement
        profile, _ = Profile.objects.get_or_create(user=request.user)
        measurement = Measurement.objects.create(
            device=device,
            performed_by=profile,
            parameters={'selected': parameters}
        )
        return redirect('measurement_detail', pk=measurement.id)
    
    return render(request, 'core/measurement_new.html', {'devices': devices})


@login_required
def calibration_view(request):
    devices = Device.objects.all()
    if request.method == 'POST':
        device_id = request.POST.get('device')
        device = get_object_or_404(Device, pk=device_id)
        
        # Create calibration data
        CalibrationData.objects.create(
            device=device,
            data={'status': 'completed', 'method': 'standard'}
        )
        return redirect('calibration')
    
    calibrations = CalibrationData.objects.select_related('device').order_by('-created_at')[:10]
    return render(request, 'core/calibration.html', {'devices': devices, 'calibrations': calibrations})


@login_required
def sensor_measurement_view(request):
    """Live sensor measurement page with proximity and light sensors"""
    return render(request, 'core/sensor_measurement.html')
