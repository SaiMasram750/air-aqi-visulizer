# Quick Start Guide

Get your Home Security IoT System up and running in minutes!

## 1. Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 2. Run the Application

```bash
streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

## 3. Using the Dashboard

### First Time Setup

1. **Check the Sidebar**: All settings are in the left sidebar
2. **Select Data Source**: Start with "Simulated" to see how it works
3. **Enable Auto-refresh**: Check the "Auto-refresh (1 sec)" box for live updates
4. **Adjust Thresholds**: Set your preferred temperature threshold and motion sensitivity

### Understanding the Dashboard

#### Alert Section (Top)
- Shows active alerts in colored boxes
- 🟢 Green = All systems normal
- 🟡 Yellow = Warning (door open, motion detected)
- 🔴 Red = Danger (high temperature, smoke detected)

#### Sensor Metrics (Middle)
- Real-time readings from all sensors
- Delta indicators show changes from thresholds
- Color-coded for quick status assessment

#### Charts (Bottom)
- Temperature trend over time with threshold line
- Motion detection timeline
- Interactive - hover for details, zoom, and pan

#### Event Log (Bottom)
- Chronological list of all security events
- Color-coded by severity
- Click "Clear Event Log" to reset

### Sidebar Controls

#### Data Source
- **Simulated**: Generates random sensor data (great for testing)
- **Live Sensors (MQTT)**: Connect to real sensors via MQTT broker
- **Live Sensors (HTTP API)**: Connect via REST API

#### Alert Thresholds
- **Temperature Threshold**: Set max safe temperature (15-40°C)
- **Motion Sensitivity**: Adjust detection sensitivity (0.0-1.0)

#### Alert Preferences
- **Enable Sound Alerts**: Toggle audio notifications (visual indicator only in demo)

#### Sensor Status
- Shows connection status for each sensor
- 🟢 Online / 🔴 Offline

## 4. Testing with Simulated Data

The app starts in simulation mode by default:

1. Watch the metrics update every second
2. Observe alerts when thresholds are crossed
3. Check the event log for recorded events
4. Experiment with different threshold settings

## 5. Connecting Real Sensors

### Option A: MQTT (Recommended)

1. **Set up MQTT Broker**:
   ```bash
   # Install Mosquitto (example for Ubuntu/Debian)
   sudo apt-get install mosquitto mosquitto-clients
   
   # Or use a cloud broker like HiveMQ (no installation needed)
   ```

2. **Configure Sensors**:
   - Use the ESP32 example code (`esp32_example.ino`)
   - Or Raspberry Pi example (`raspberry_pi_example.py`)
   - Update WiFi credentials and MQTT broker address

3. **Update App**:
   - In sidebar, select "Live Sensors (MQTT)"
   - The app will connect to the broker automatically

### Option B: HTTP API

1. **Create API Endpoint** that returns JSON:
   ```json
   {
     "motion": 0,
     "door": "Closed",
     "temperature": 22.5,
     "smoke": 0,
     "humidity": 45.2
   }
   ```

2. **Update `app.py`**:
   - Modify `get_live_sensor_data()` function
   - Add your API endpoint URL

3. **Select in App**:
   - Choose "Live Sensors (HTTP API)" in sidebar

## 6. Hardware Setup Examples

### ESP32 with Sensors

**Required Components**:
- ESP32 development board
- PIR motion sensor (HC-SR501)
- Magnetic door sensor
- DHT22 temperature/humidity sensor
- MQ-2 smoke sensor
- Jumper wires

**Connections** (see `esp32_example.ino` for details):
- PIR → GPIO 13
- Door → GPIO 12
- DHT22 → GPIO 14
- MQ-2 → GPIO 34

**Upload Code**:
1. Open `esp32_example.ino` in Arduino IDE
2. Install required libraries (WiFi, PubSubClient, DHT)
3. Update WiFi and MQTT credentials
4. Upload to ESP32

### Raspberry Pi with Sensors

**Required Components**:
- Raspberry Pi (any model with GPIO)
- Same sensors as ESP32 setup

**Setup**:
1. Connect sensors to GPIO pins (see `raspberry_pi_example.py`)
2. Install dependencies:
   ```bash
   pip install paho-mqtt RPi.GPIO adafruit-circuitpython-dht
   ```
3. Run the script:
   ```bash
   python raspberry_pi_example.py
   ```

## 7. Troubleshooting

### App won't start
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Check Python version
python --version  # Should be 3.8+
```

### No data showing
- Ensure auto-refresh is enabled
- Check browser console for errors (F12)
- Try refreshing the page

### MQTT connection fails
- Verify broker is running: `mosquitto -v`
- Check firewall settings
- Test with MQTT client: `mosquitto_sub -h localhost -t "home/sensors/#"`

### Sensors not detected
- Check wiring connections
- Verify GPIO pin numbers in code
- Test sensors individually with multimeter

## 8. Next Steps

### Customize Your System
- Add more sensors (water leak, glass break, etc.)
- Adjust alert thresholds for your environment
- Modify UI colors and layout in `app.py`

### Enhance Functionality
- Add email/SMS notifications
- Integrate with smart home platforms
- Set up camera triggers on motion detection
- Create automation rules

### Deploy for Production
- Set up on dedicated Raspberry Pi
- Configure to start on boot
- Add authentication (Streamlit supports this)
- Use reverse proxy (nginx) for HTTPS

## 9. Tips & Best Practices

### Performance
- Limit auto-refresh rate for slower devices
- Reduce data history length if memory is limited
- Use MQTT for better performance than HTTP polling

### Security
- Change default MQTT credentials
- Use TLS/SSL for MQTT connections
- Implement authentication for web access
- Keep sensors on isolated network

### Reliability
- Add battery backup for critical sensors
- Implement sensor health checks
- Log data to database for analysis
- Set up monitoring alerts for system failures

## 10. Getting Help

### Resources
- Check `README.md` for detailed documentation
- Review example code in integration files
- Visit Streamlit documentation: https://docs.streamlit.io

### Common Issues
- **Slow performance**: Disable auto-refresh or increase interval
- **Missing data**: Check sensor connections and MQTT topics
- **Chart not updating**: Clear browser cache and reload

---

**Enjoy your Home Security IoT System!** 🏠🔒

For questions or issues, please refer to the main README.md or open an issue on the repository.
