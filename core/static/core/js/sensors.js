// Proximity Sensor Access Module
class ProximitySensor {
  constructor() {
    this.sensor = null;
    this.isSupported = 'ProximitySensor' in window;
    this.listeners = [];
  }

  async init() {
    if (!this.isSupported) {
      console.warn('Proximity sensor not supported');
      return false;
    }

    try {
      const result = await navigator.permissions.query({ name: 'proximity' });
      if (result.state === 'denied') {
        console.warn('Proximity sensor permission denied');
        return false;
      }

      this.sensor = new ProximitySensor();
      return true;
    } catch (error) {
      console.error('Proximity sensor init error:', error);
      return false;
    }
  }

  async start() {
    if (!this.sensor) {
      await this.init();
    }

    if (this.sensor) {
      this.sensor.addEventListener('reading', () => {
        this.listeners.forEach(callback => {
          callback({
            distance: this.sensor.distance,
            max: this.sensor.max,
            near: this.sensor.near
          });
        });
      });

      this.sensor.addEventListener('error', event => {
        console.error('Proximity sensor error:', event.error);
      });

      this.sensor.start();
    }
  }

  stop() {
    if (this.sensor) {
      this.sensor.stop();
    }
  }

  onChange(callback) {
    this.listeners.push(callback);
  }

  // Fallback for devices without ProximitySensor API
  // Uses device orientation as proximity detection
  useFallback() {
    if ('DeviceOrientationEvent' in window) {
      window.addEventListener('deviceorientation', (event) => {
        // Approximate proximity based on device tilt
        const tilt = Math.abs(event.beta);
        const isNear = tilt > 45 && tilt < 135;
        
        this.listeners.forEach(callback => {
          callback({
            distance: isNear ? 0 : 100,
            max: 100,
            near: isNear,
            fallback: true
          });
        });
      });
    }
  }
}

// Ambient Light Sensor (alternative for spectral analysis)
class AmbientLightSensor {
  constructor() {
    this.sensor = null;
    this.isSupported = 'AmbientLightSensor' in window;
  }

  async init() {
    if (!this.isSupported) {
      console.warn('Ambient light sensor not supported');
      return false;
    }

    try {
      const result = await navigator.permissions.query({ name: 'ambient-light-sensor' });
      if (result.state === 'denied') {
        return false;
      }

      this.sensor = new AmbientLightSensor();
      return true;
    } catch (error) {
      console.error('Ambient light sensor error:', error);
      return false;
    }
  }

  async start(callback) {
    if (!this.sensor) {
      await this.init();
    }

    if (this.sensor) {
      this.sensor.addEventListener('reading', () => {
        callback({
          illuminance: this.sensor.illuminance
        });
      });

      this.sensor.start();
    }
  }

  stop() {
    if (this.sensor) {
      this.sensor.stop();
    }
  }
}

// Export for use in templates
window.ProximitySensor = ProximitySensor;
window.AmbientLightSensor = AmbientLightSensor;
