# Project Structure

## Overview
Complete Home Security IoT System with Streamlit web interface, MQTT/HTTP integration, and hardware examples.

## File Structure

```
home-security-iot/
│
├── app.py                          # Main Streamlit application ⭐
├── requirements.txt                # Python dependencies
├── config.json                     # Configuration file
│
├── README.md                       # Full documentation
├── QUICKSTART.md                   # Quick start guide
├── PROJECT_STRUCTURE.md            # This file
│
├── mqtt_client.py                  # MQTT client implementation
├── api_server_example.py           # HTTP API server example
├── test_mqtt.py                    # MQTT testing utility
│
├── raspberry_pi_example.py         # Raspberry Pi sensor code
├── esp32_example.ino               # ESP32 Arduino code
│
└── .gitignore                      # Git ignore rules
```

## Core Files

### app.py
**Purpose**: Main Streamlit web application  
**Features**:
- Real-time sensor dashboard
- Interactive charts (Plotly)
- Alert system with visual indicators
- Event logging with timestamps
- Settings panel for configuration
- Auto-refresh capability
- Responsive design

**Key Components**:
- `simulate_sensor_data()` - Generates test data
- `get_live_sensor_data()` - Placeholder for real sensors
- `check_alerts()` - Alert logic and thresholds
- `render_sensor_status()` - Connection indicators
- Session state management
- Custom CSS styling

### requirements.txt
**Dependencies**:
- `streamlit` - Web framework
- `pandas` - Data manipulation
- `numpy` - Numerical operations
- `plotly` - Interactive charts
- `paho-mqtt` - MQTT client
- `requests` - HTTP requests
- `flask` - API server
- `flask-cors` - CORS support

## Integration Files

### mqtt_client.py
**Purpose**: MQTT client for sensor communication  
**Features**:
- Connect to MQTT broker
- Subscribe to sensor topics
- Publish test data
- Handle disconnections
- Data parsing and validation

**Usage**:
```python
from mqtt_client import SecurityMQTTClient
client = SecurityMQTTClient()
client.connect()
data = client.get_sensor_data()
```

### api_server_example.py
**Purpose**: REST API server for HTTP-based sensors  
**Endpoints**:
- `GET /api/sensors` - Get all sensor data
- `GET /api/sensors/<name>` - Get specific sensor
- `POST /api/sensors` - Update sensor data
- `GET /api/status` - System status
- `GET /health` - Health check

**Usage**:
```bash
python api_server_example.py
# API available at http://localhost:5000
```

### test_mqtt.py
**Purpose**: MQTT testing and debugging utility  
**Features**:
- Publish test data
- Subscribe and listen
- Interactive menu
- Connection testing

**Usage**:
```bash
python test_mqtt.py
```

## Hardware Examples

### raspberry_pi_example.py
**Purpose**: Raspberry Pi sensor node implementation  
**Sensors Supported**:
- PIR Motion (GPIO 17)
- Door Sensor (GPIO 27)
- DHT22 Temp/Humidity (GPIO 4)
- MQ-2 Smoke (GPIO 22)

**Features**:
- GPIO pin management
- MQTT publishing
- Error handling
- Simulation mode
- Auto-reconnect

**Usage**:
```bash
python raspberry_pi_example.py
```

### esp32_example.ino
**Purpose**: ESP32/Arduino sensor node  
**Sensors Supported**:
- PIR Motion (GPIO 13)
- Door Sensor (GPIO 12)
- DHT22 (GPIO 14)
- MQ-2 Smoke (GPIO 34)

**Features**:
- WiFi connectivity
- MQTT publishing
- Sensor reading loops
- Connection management

**Usage**:
1. Open in Arduino IDE
2. Install libraries (WiFi, PubSubClient, DHT)
3. Update credentials
4. Upload to ESP32

## Configuration Files

### config.json
**Purpose**: Centralized configuration  
**Sections**:
- MQTT broker settings
- HTTP API endpoints
- Sensor thresholds
- Alert preferences

**Example**:
```json
{
  "mqtt": {
    "broker": "broker.hivemq.com",
    "port": 1883
  },
  "thresholds": {
    "temperature_max": 30.0
  }
}
```

## Documentation Files

### README.md
- Complete project documentation
- Feature descriptions
- Installation instructions
- Integration guides
- Hardware compatibility
- Troubleshooting

### QUICKSTART.md
- Step-by-step setup guide
- Quick testing procedures
- Common configurations
- Tips and best practices

### PROJECT_STRUCTURE.md (this file)
- File organization
- Component descriptions
- Usage examples
- Architecture overview

## Data Flow

### Simulated Mode
```
app.py → simulate_sensor_data() → Dashboard → Alerts
```

### MQTT Mode
```
IoT Device → MQTT Broker → mqtt_client.py → app.py → Dashboard
```

### HTTP API Mode
```
IoT Device → api_server_example.py → app.py → Dashboard
```

## Key Features by File

| Feature | File | Description |
|---------|------|-------------|
| Dashboard UI | app.py | Main interface |
| Real-time Charts | app.py | Plotly visualizations |
| Alert System | app.py | Threshold monitoring |
| Event Logging | app.py | Timestamped events |
| MQTT Client | mqtt_client.py | Broker communication |
| HTTP API | api_server_example.py | REST endpoints |
| RPi Integration | raspberry_pi_example.py | GPIO sensors |
| ESP32 Integration | esp32_example.ino | Arduino code |
| Testing | test_mqtt.py | MQTT debugging |

## Customization Points

### Adding New Sensors
1. Update `simulate_sensor_data()` in app.py
2. Add metric display in dashboard section
3. Update `check_alerts()` for new thresholds
4. Add to sensor_status dictionary

### Changing UI Theme
1. Modify CSS in `st.markdown()` section
2. Update color schemes in Plotly charts
3. Adjust card styling and shadows

### Integration Methods
1. **MQTT**: Modify `mqtt_client.py`
2. **HTTP**: Update `api_server_example.py`
3. **Direct**: Add custom integration in `get_live_sensor_data()`

## Development Workflow

### 1. Local Testing
```bash
# Install dependencies
pip install -r requirements.txt

# Run app in simulated mode
streamlit run app.py
```

### 2. MQTT Testing
```bash
# Terminal 1: Start test publisher
python test_mqtt.py

# Terminal 2: Run app
streamlit run app.py
# Select "Live Sensors (MQTT)" in sidebar
```

### 3. API Testing
```bash
# Terminal 1: Start API server
python api_server_example.py

# Terminal 2: Run app
streamlit run app.py
# Select "Live Sensors (HTTP API)" in sidebar
```

### 4. Hardware Integration
```bash
# On Raspberry Pi
python raspberry_pi_example.py

# On development machine
streamlit run app.py
```

## Deployment Options

### Local Network
- Run on Raspberry Pi
- Access from any device on network
- Use `streamlit run app.py --server.address 0.0.0.0`

### Cloud Deployment
- Deploy to Streamlit Cloud (free)
- Use Heroku, AWS, or DigitalOcean
- Configure MQTT broker access

### Docker
```dockerfile
FROM python:3.9
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["streamlit", "run", "app.py"]
```

## Security Considerations

### Production Checklist
- [ ] Change default MQTT credentials
- [ ] Enable TLS/SSL for MQTT
- [ ] Add authentication to Streamlit
- [ ] Use environment variables for secrets
- [ ] Implement rate limiting on API
- [ ] Set up firewall rules
- [ ] Regular security updates

## Performance Tips

### Optimization
- Reduce auto-refresh rate for slower devices
- Limit historical data points (maxlen parameter)
- Use MQTT instead of HTTP polling
- Implement data caching
- Optimize chart rendering

### Scalability
- Use Redis for session state
- Implement database for historical data
- Load balance multiple instances
- Use message queue for high-volume sensors

## Troubleshooting Guide

### Common Issues

**App won't start**
- Check Python version (3.8+)
- Reinstall dependencies
- Clear Streamlit cache

**No sensor data**
- Verify MQTT broker connection
- Check topic names match
- Test with test_mqtt.py

**Slow performance**
- Disable auto-refresh
- Reduce data history length
- Check network latency

**Charts not updating**
- Clear browser cache
- Check session state
- Verify data collection

## Future Enhancements

### Planned Features
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Email/SMS notifications
- [ ] Camera integration
- [ ] Multi-zone support
- [ ] User authentication
- [ ] Mobile app
- [ ] Voice assistant integration
- [ ] Machine learning anomaly detection
- [ ] Historical data export
- [ ] Custom alert rules engine

### Community Contributions
- Submit pull requests
- Report issues
- Share hardware configurations
- Contribute documentation

## Resources

### Documentation
- Streamlit: https://docs.streamlit.io
- MQTT: https://mqtt.org
- Plotly: https://plotly.com/python
- Flask: https://flask.palletsprojects.com

### Hardware
- Raspberry Pi: https://www.raspberrypi.org
- ESP32: https://www.espressif.com
- Arduino: https://www.arduino.cc

### MQTT Brokers
- Mosquitto: https://mosquitto.org
- HiveMQ: https://www.hivemq.com
- CloudMQTT: https://www.cloudmqtt.com

## License
MIT License - Free to use and modify

## Support
- Open issues on repository
- Check documentation
- Community forums

---

**Last Updated**: 2025-11-08  
**Version**: 1.0.0
