# Home Security IoT System

A comprehensive Streamlit web application for monitoring and managing home security IoT sensors with real-time alerts and data visualization.

## Features

- 🎯 **Real-time Sensor Monitoring**: Motion, door status, temperature, smoke detection, and humidity
- 📊 **Interactive Dashboard**: Live charts and metrics with historical data tracking
- 🚨 **Smart Alerts**: Visual alerts when thresholds are crossed with configurable settings
- 🔄 **Dual Mode Operation**: Switch between simulated data and live sensor input
- ⚙️ **Customizable Settings**: Configure thresholds, sensitivity, and alert preferences
- 📋 **Event Logging**: Comprehensive log of all security events with timestamps
- 🔌 **Connection Status**: Real-time indicator for each sensor's connectivity
- 📱 **Responsive Design**: Clean UI suitable for desktop and mobile devices
- 🔧 **Integration Ready**: Placeholder code for MQTT and HTTP API integration

## Installation

1. Clone this repository or download the files
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

## Configuration

### Settings Panel (Sidebar)

- **Data Source**: Choose between simulated data or live sensors
- **Temperature Threshold**: Set the maximum safe temperature (15-40°C)
- **Motion Sensitivity**: Adjust motion detection sensitivity (0.0-1.0)
- **Sound Alerts**: Enable/disable audio notifications
- **Sensor Status**: View connection status for all sensors

### Alert Thresholds

- **Motion**: Triggers when motion is detected
- **Door**: Alerts when door is opened
- **Temperature**: Warns when temperature exceeds threshold
- **Smoke**: Critical alert for smoke detection

## Integration with Real Sensors

### MQTT Integration (Recommended for Raspberry Pi / ESP32)

1. Install MQTT broker (e.g., Mosquitto) or use a cloud broker
2. Update the `get_live_sensor_data()` function in `app.py`
3. Configure your IoT devices to publish to topics like:
   - `home/sensors/motion`
   - `home/sensors/door`
   - `home/sensors/temperature`
   - `home/sensors/smoke`

Example ESP32 code is provided in the Integration Guide within the app.

### HTTP API Integration

1. Set up a REST API endpoint that returns sensor data in JSON format
2. Update the `get_live_sensor_data()` function to call your API
3. Expected JSON format:

```json
{
  "motion": 0,
  "door": "Closed",
  "temperature": 22.5,
  "smoke": 0,
  "humidity": 45.2
}
```

## Hardware Compatibility

This app is designed to work with:

- **Raspberry Pi** (any model with GPIO)
- **ESP32** / **ESP8266** microcontrollers
- **Arduino** with WiFi/Ethernet shield
- Any IoT device that can send data via MQTT or HTTP

### Recommended Sensors

- PIR Motion Sensor (HC-SR501)
- Magnetic Door/Window Sensor
- DHT22 Temperature & Humidity Sensor
- MQ-2 Smoke/Gas Sensor

## Project Structure

```
.
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── config.json        # Configuration file (optional)
```

## Features in Detail

### Dashboard Metrics
- Real-time sensor readings with color-coded status
- Delta indicators showing changes from thresholds
- Last update timestamp

### Historical Charts
- Temperature trend line with threshold indicator
- Motion detection timeline
- Interactive Plotly charts with zoom and pan

### Event Log
- Timestamped entries for all security events
- Color-coded by severity (info, warning, danger)
- Exportable to CSV for analysis
- Automatic log rotation (keeps last 100 events)

### Auto-refresh
- Optional 1-second auto-refresh for real-time monitoring
- Manual refresh available via Streamlit's built-in controls

## Customization

### Adding New Sensors

1. Add sensor to `simulate_sensor_data()` function
2. Update `check_alerts()` to include new threshold checks
3. Add metric display in the dashboard section
4. Update sensor status dictionary

### Styling

Modify the CSS in the `st.markdown()` section to customize:
- Card colors and shadows
- Alert box styling
- Status indicator appearance
- Responsive breakpoints

## Troubleshooting

### App won't start
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version (3.8+ required)

### Sensors not connecting
- Verify MQTT broker is running and accessible
- Check network connectivity
- Confirm sensor topics match subscription patterns

### Charts not displaying
- Clear browser cache
- Check that data is being collected in session state
- Verify Plotly is installed correctly

## Future Enhancements

- [ ] Email/SMS notifications
- [ ] Camera integration with motion detection
- [ ] Historical data export to CSV/Excel
- [ ] Multi-zone monitoring
- [ ] User authentication and access control
- [ ] Mobile app companion
- [ ] Voice assistant integration (Alexa, Google Home)
- [ ] Machine learning for anomaly detection

## License

MIT License - feel free to use and modify for your projects

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## Support

For questions or issues, please open an issue on the repository or contact the maintainer.

---

**Note**: This is a demonstration application. For production use, implement proper security measures, authentication, and error handling.
