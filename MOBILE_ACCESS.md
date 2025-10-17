# 📱 Mobile Access Guide - DeepSpectrum Analytics

## Overview
Your Python/Django app now works as a **Progressive Web App (PWA)** with full mobile support and device sensor access!

## ✨ What's New

### 1. Progressive Web App (PWA)
- ✅ Installable on iOS and Android
- ✅ Works offline with Service Worker caching
- ✅ Native app-like experience
- ✅ Appears on home screen with app icon
- ✅ Fast loading with cached assets

### 2. Live Sensor Page (`/sensor-measurement/`)
- ✅ **Proximity Sensor**: Detects objects near your phone
- ✅ **Ambient Light Sensor**: Measures illuminance in lux
- ✅ **Real-time Chart**: Live visualization of sensor data
- ✅ **Data Capture**: Save sensor readings to database
- ✅ **Fallback Support**: Works even without native sensor APIs

## 🚀 How to Access from Your Phone

### Step 1: Get Your Computer's IP Address

**On Windows PowerShell:**
```powershell
ipconfig
```
Look for "IPv4 Address" - Example: `192.168.1.100`

### Step 2: Start Server with Network Access

```powershell
cd 'C:\Users\Muthu Manoj L\Downloads\MyApp\majorupdate\majorupdate_python'
.\.venv\Scripts\Activate.ps1
python manage.py runserver 0.0.0.0:8000
```

### Step 3: Access from Your Phone

**Make sure your phone is on the same WiFi network!**

Open your phone's browser:
- Chrome (Android): `http://YOUR_IP:8000/`
- Safari (iOS): `http://YOUR_IP:8000/`

Example: `http://192.168.1.100:8000/`

### Step 4: Install as PWA

#### Android (Chrome):
1. Open the menu (⋮) in the top-right
2. Tap "Install app" or "Add to Home screen"
3. Confirm the installation
4. App appears on your home screen!

#### iOS (Safari):
1. Tap the Share button (□↑)
2. Scroll down and tap "Add to Home Screen"
3. Name it "DeepSpectrum" and tap "Add"
4. Launch from home screen!

## 🔬 Using the Sensor Features

### Navigate to Live Sensors:
1. Login to the app
2. Go to Dashboard
3. Click "📱 Live Sensors" button
4. Or visit: `http://YOUR_IP:8000/sensor-measurement/`

### Proximity Sensor:
1. Click "Start Proximity Sensor"
2. Grant permission when prompted
3. Move your hand near the phone
4. See real-time distance readings
5. Status shows "🔴 Object Near" or "🟢 Clear"

### Ambient Light Sensor:
1. Click "Start Light Sensor"
2. See current illuminance in lux
3. Cover phone or move to different lighting
4. Values update in real-time

### Save Measurements:
1. Let sensors run for a few seconds to collect data
2. Click "📸 Capture Spectrum" to mark a point
3. Click "💾 Save Measurement" to store in database
4. View saved data in Measurements section

## 🛠️ Technical Details

### Files Added:

1. **`core/static/core/manifest.json`**
   - PWA configuration
   - App name, icons, colors, shortcuts

2. **`core/static/core/sw.js`**
   - Service Worker for offline caching
   - Caches dashboard, devices, CSS, login

3. **`core/static/core/js/sensors.js`**
   - ProximitySensor class
   - AmbientLightSensor class
   - DeviceOrientation fallback

4. **`core/templates/core/sensor_measurement.html`**
   - Live sensor measurement page
   - Real-time Chart.js visualization
   - Sensor controls and data capture

5. **`core/templates/core/base.html`** (updated)
   - PWA manifest link
   - Service Worker registration
   - Mobile viewport meta tags
   - Install prompt handling

6. **`generate_icons.py`**
   - Script to generate PWA icons
   - Creates 192x192 and 512x512 PNG files

### Browser Compatibility:

| Feature | Chrome (Android) | Safari (iOS) | Edge | Firefox |
|---------|------------------|--------------|------|---------|
| PWA Install | ✅ | ✅ | ✅ | ⚠️ |
| Proximity Sensor | ✅ | ❌ | ⚠️ | ❌ |
| Light Sensor | ✅ | ⚠️ | ⚠️ | ❌ |
| Service Worker | ✅ | ✅ | ✅ | ✅ |
| Offline Mode | ✅ | ✅ | ✅ | ✅ |

**Note**: The app includes fallbacks using DeviceOrientation API when native sensors aren't available.

## 🔒 Security Notes

### HTTPS Requirement:
Sensor APIs require a "secure context":
- ✅ `localhost` or `127.0.0.1` (works for testing)
- ✅ `https://` (required for production)
- ❌ `http://` on non-local networks (sensors won't work)

### For Production:
Deploy to a platform with HTTPS:
- Render.com (automatic HTTPS)
- Fly.io (automatic HTTPS)
- Heroku (automatic HTTPS)
- Railway.app (automatic HTTPS)

Then your phone can access sensors from anywhere!

## 🐛 Troubleshooting

### Problem: Can't access from phone
**Solution**: 
- Check phone is on same WiFi as computer
- Check Windows Firewall isn't blocking port 8000
- Try: `python manage.py runserver 0.0.0.0:8000` (note the 0.0.0.0)

### Problem: Sensors not working
**Solution**:
- Check you granted permissions when prompted
- Ensure using HTTPS or localhost
- Try the fallback (tilt phone for proximity)
- Check browser console for error messages

### Problem: Can't install PWA
**Solution**:
- Ensure manifest.json is loading (check DevTools → Application → Manifest)
- Check Service Worker is registered (DevTools → Application → Service Workers)
- Try generating icons: `python generate_icons.py`

### Problem: Offline mode not working
**Solution**:
- Check Service Worker status in DevTools
- Clear browser cache and reload
- Ensure sw.js is being served correctly

### Problem: Icons not showing
**Solution**:
```powershell
pip install Pillow
python generate_icons.py
python manage.py collectstatic --noinput
```

## 📝 Next Steps

### For Development:
1. Test on actual device to verify sensors work
2. Grant permissions when prompted
3. Try proximity sensor with hand movements
4. Test light sensor in different environments

### For Production:
1. Deploy to a hosting platform (Render, Fly.io, etc.)
2. Configure HTTPS (automatic on most platforms)
3. Update `ALLOWED_HOSTS` in settings
4. Set `DEBUG=False` in environment variables
5. Use managed PostgreSQL database

### Future Enhancements:
- 🔮 Add gyroscope and accelerometer support
- 🔮 Bluetooth connection to ESP32 spectrometer
- 🔮 WebRTC for real-time data streaming
- 🔮 Push notifications for measurement completion
- 🔮 Background sync for offline measurements

## 🎉 Success Checklist

- [ ] Server running with `0.0.0.0:8000`
- [ ] Can access from phone browser
- [ ] PWA install prompt appears
- [ ] App installed on home screen
- [ ] Login works on mobile
- [ ] Dashboard loads
- [ ] Live Sensors page accessible
- [ ] Proximity sensor starts (or fallback works)
- [ ] Light sensor shows readings
- [ ] Chart updates in real-time
- [ ] Can save measurements
- [ ] Offline mode works (turn off WiFi and reload)

## 📚 Resources

- Django PWA Guide: https://web.dev/progressive-web-apps/
- Sensor APIs: https://developer.mozilla.org/en-US/docs/Web/API/Sensor_APIs
- Service Workers: https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API
- Chart.js: https://www.chartjs.org/

---

**Need Help?**
Check the main README.md for detailed deployment instructions and troubleshooting.

**Developer**: Muthu Manoj L
**Project**: DeepSpectrum Analytics - Python/Django PWA
