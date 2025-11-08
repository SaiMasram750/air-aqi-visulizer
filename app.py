import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import plotly.graph_objects as go
from collections import deque
import json

# Page configuration
st.set_page_config(
    page_title="Home Security IoT System",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'event_log' not in st.session_state:
    st.session_state.event_log = deque(maxlen=100)
if 'sensor_data' not in st.session_state:
    st.session_state.sensor_data = {
        'motion': deque(maxlen=50),
        'temperature': deque(maxlen=50),
        'timestamps': deque(maxlen=50)
    }
if 'settings' not in st.session_state:
    st.session_state.settings = {
        'temp_threshold': 30.0,
        'motion_sensitivity': 0.7,
        'enable_sound': False,
        'data_source': 'simulated'
    }
if 'sensor_status' not in st.session_state:
    st.session_state.sensor_status = {
        'motion': True,
        'door': True,
        'temperature': True,
        'smoke': True
    }

# Custom CSS
st.markdown("""
<style>
    .sensor-card {
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .alert-box {
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
        font-weight: bold;
    }
    .alert-danger {
        background-color: #ff4444;
        color: white;
    }
    .alert-warning {
        background-color: #ffaa00;
        color: white;
    }
    .alert-safe {
        background-color: #00C851;
        color: white;
    }
    .status-indicator {
        display: inline-block;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        margin-right: 8px;
    }
    .status-online {
        background-color: #00C851;
    }
    .status-offline {
        background-color: #ff4444;
    }
</style>
""", unsafe_allow_html=True)

def log_event(event_type, message, severity="info"):
    """Add event to log"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    st.session_state.event_log.appendleft({
        'timestamp': timestamp,
        'type': event_type,
        'message': message,
        'severity': severity
    })

def simulate_sensor_data():
    """Generate simulated sensor data"""
    return {
        'motion': np.random.choice([0, 1], p=[0.8, 0.2]),
        'door': np.random.choice(['Closed', 'Open'], p=[0.9, 0.1]),
        'temperature': np.random.normal(22, 3),
        'smoke': np.random.choice([0, 1], p=[0.99, 0.01]),
        'humidity': np.random.uniform(40, 60)
    }

def get_live_sensor_data():
    """Placeholder for live sensor data integration"""
    # TODO: Implement MQTT or HTTP API integration
    # Example MQTT:
    # import paho.mqtt.client as mqtt
    # client = mqtt.Client()
    # client.connect("broker.hivemq.com", 1883, 60)
    
    # Example HTTP API:
    # import requests
    # response = requests.get("http://your-sensor-api/data")
    # return response.json()
    
    return simulate_sensor_data()

def check_alerts(data):
    """Check sensor data against thresholds and trigger alerts"""
    alerts = []
    
    if data['motion'] == 1:
        alerts.append(('Motion Detected', '🚨 Motion sensor triggered!', 'danger'))
        log_event('Motion', 'Motion detected in monitored area', 'warning')
    
    if data['door'] == 'Open':
        alerts.append(('Door Alert', '🚪 Door is open!', 'warning'))
        log_event('Door', 'Door opened', 'warning')
    
    if data['temperature'] > st.session_state.settings['temp_threshold']:
        alerts.append(('Temperature Alert', f'🌡️ High temperature: {data["temperature"]:.1f}°C', 'danger'))
        log_event('Temperature', f'Temperature exceeded threshold: {data["temperature"]:.1f}°C', 'danger')
    
    if data['smoke'] == 1:
        alerts.append(('Smoke Detected', '🔥 SMOKE DETECTED! Evacuate immediately!', 'danger'))
        log_event('Smoke', 'Smoke detected - CRITICAL', 'danger')
    
    return alerts

def render_sensor_status(sensor_name, is_online):
    """Render connection status indicator"""
    status_class = "status-online" if is_online else "status-offline"
    status_text = "Online" if is_online else "Offline"
    return f'<span class="status-indicator {status_class}"></span>{status_text}'

# Sidebar - Settings and Controls
with st.sidebar:
    st.title("⚙️ Settings")
    
    st.subheader("Data Source")
    data_source = st.radio(
        "Select data source:",
        ["Simulated", "Live Sensors (MQTT)", "Live Sensors (HTTP API)"],
        index=0
    )
    st.session_state.settings['data_source'] = data_source.lower().replace(" ", "_")
    
    st.divider()
    
    st.subheader("Alert Thresholds")
    st.session_state.settings['temp_threshold'] = st.slider(
        "Temperature Threshold (°C)",
        min_value=15.0,
        max_value=40.0,
        value=30.0,
        step=0.5
    )
    
    st.session_state.settings['motion_sensitivity'] = st.slider(
        "Motion Sensitivity",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1
    )
    
    st.divider()
    
    st.subheader("Alert Preferences")
    st.session_state.settings['enable_sound'] = st.checkbox("Enable Sound Alerts", value=False)
    
    st.divider()
    
    st.subheader("Sensor Status")
    for sensor in ['motion', 'door', 'temperature', 'smoke']:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"**{sensor.capitalize()}**")
        with col2:
            st.markdown(
                render_sensor_status(sensor, st.session_state.sensor_status[sensor]),
                unsafe_allow_html=True
            )

# Main Dashboard
st.title("🏠 Home Security IoT System")
st.markdown("Real-time monitoring and alerts for your smart home")

# Auto-refresh
auto_refresh = st.checkbox("Auto-refresh (1 sec)", value=True)

# Get sensor data
if st.session_state.settings['data_source'] == 'simulated':
    sensor_data = simulate_sensor_data()
else:
    sensor_data = get_live_sensor_data()

# Check for alerts
alerts = check_alerts(sensor_data)

# Display alerts
if alerts:
    st.subheader("🚨 Active Alerts")
    for title, message, severity in alerts:
        alert_class = f"alert-{severity}"
        st.markdown(f'<div class="alert-box {alert_class}">{message}</div>', unsafe_allow_html=True)
        if st.session_state.settings['enable_sound']:
            st.markdown("🔊 *Sound alert would play here*")
else:
    st.markdown('<div class="alert-box alert-safe">✅ All systems normal</div>', unsafe_allow_html=True)

st.divider()

# Sensor Dashboard
st.subheader("📊 Sensor Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="🚶 Motion",
        value="Detected" if sensor_data['motion'] == 1 else "Clear",
        delta="Active" if sensor_data['motion'] == 1 else None,
        delta_color="inverse"
    )

with col2:
    st.metric(
        label="🚪 Door",
        value=sensor_data['door'],
        delta="Alert" if sensor_data['door'] == 'Open' else None,
        delta_color="inverse"
    )

with col3:
    st.metric(
        label="🌡️ Temperature",
        value=f"{sensor_data['temperature']:.1f}°C",
        delta=f"{sensor_data['temperature'] - st.session_state.settings['temp_threshold']:.1f}°C" if sensor_data['temperature'] > st.session_state.settings['temp_threshold'] else None,
        delta_color="inverse"
    )

with col4:
    st.metric(
        label="💨 Smoke",
        value="DETECTED!" if sensor_data['smoke'] == 1 else "Clear",
        delta="DANGER" if sensor_data['smoke'] == 1 else None,
        delta_color="inverse"
    )

# Additional metrics
col5, col6 = st.columns(2)

with col5:
    st.metric(
        label="💧 Humidity",
        value=f"{sensor_data['humidity']:.1f}%"
    )

with col6:
    st.metric(
        label="⏰ Last Update",
        value=datetime.now().strftime("%H:%M:%S")
    )

st.divider()

# Charts
st.subheader("📈 Historical Data")

# Update sensor data history
current_time = datetime.now()
st.session_state.sensor_data['timestamps'].append(current_time)
st.session_state.sensor_data['motion'].append(sensor_data['motion'])
st.session_state.sensor_data['temperature'].append(sensor_data['temperature'])

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    # Temperature chart
    if len(st.session_state.sensor_data['temperature']) > 0:
        fig_temp = go.Figure()
        fig_temp.add_trace(go.Scatter(
            x=list(st.session_state.sensor_data['timestamps']),
            y=list(st.session_state.sensor_data['temperature']),
            mode='lines+markers',
            name='Temperature',
            line=dict(color='#FF6B6B', width=2)
        ))
        fig_temp.add_hline(
            y=st.session_state.settings['temp_threshold'],
            line_dash="dash",
            line_color="red",
            annotation_text="Threshold"
        )
        fig_temp.update_layout(
            title="Temperature Over Time",
            xaxis_title="Time",
            yaxis_title="Temperature (°C)",
            height=300,
            margin=dict(l=0, r=0, t=30, b=0)
        )
        st.plotly_chart(fig_temp, use_container_width=True)

with col_chart2:
    # Motion detection chart
    if len(st.session_state.sensor_data['motion']) > 0:
        fig_motion = go.Figure()
        fig_motion.add_trace(go.Scatter(
            x=list(st.session_state.sensor_data['timestamps']),
            y=list(st.session_state.sensor_data['motion']),
            mode='lines+markers',
            name='Motion',
            line=dict(color='#4ECDC4', width=2),
            fill='tozeroy'
        ))
        fig_motion.update_layout(
            title="Motion Detection Events",
            xaxis_title="Time",
            yaxis_title="Motion Detected",
            height=300,
            margin=dict(l=0, r=0, t=30, b=0),
            yaxis=dict(tickmode='array', tickvals=[0, 1], ticktext=['Clear', 'Detected'])
        )
        st.plotly_chart(fig_motion, use_container_width=True)

st.divider()

# Event Log
st.subheader("📋 Event Log")

if st.session_state.event_log:
    log_df = pd.DataFrame(list(st.session_state.event_log))
    
    # Color code by severity
    def highlight_severity(row):
        if row['severity'] == 'danger':
            return ['background-color: #ffcccc'] * len(row)
        elif row['severity'] == 'warning':
            return ['background-color: #fff4cc'] * len(row)
        else:
            return [''] * len(row)
    
    st.dataframe(
        log_df.style.apply(highlight_severity, axis=1),
        use_container_width=True,
        height=300
    )
    
    if st.button("Clear Event Log"):
        st.session_state.event_log.clear()
        st.rerun()
else:
    st.info("No events logged yet")

# Integration Guide
with st.expander("🔌 Integration Guide - Connect Real Sensors"):
    st.markdown("""
    ### MQTT Integration (Raspberry Pi / ESP32)
    
    ```python
    import paho.mqtt.client as mqtt
    
    def on_connect(client, userdata, flags, rc):
        client.subscribe("home/sensors/#")
    
    def on_message(client, userdata, msg):
        topic = msg.topic
        payload = json.loads(msg.payload)
        # Update sensor data based on topic
        
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect("your-mqtt-broker.com", 1883, 60)
    client.loop_start()
    ```
    
    ### HTTP API Integration
    
    ```python
    import requests
    
    def get_live_sensor_data():
        try:
            response = requests.get("http://your-sensor-api/data", timeout=5)
            return response.json()
        except Exception as e:
            st.error(f"Failed to fetch sensor data: {e}")
            return simulate_sensor_data()
    ```
    
    ### ESP32 Example Code
    
    ```cpp
    #include <WiFi.h>
    #include <PubSubClient.h>
    
    const char* ssid = "your-wifi";
    const char* password = "your-password";
    const char* mqtt_server = "broker.hivemq.com";
    
    WiFiClient espClient;
    PubSubClient client(espClient);
    
    void setup() {
        pinMode(PIR_PIN, INPUT);
        pinMode(DOOR_PIN, INPUT);
        // Connect to WiFi and MQTT
    }
    
    void loop() {
        int motion = digitalRead(PIR_PIN);
        client.publish("home/sensors/motion", String(motion).c_str());
        delay(1000);
    }
    ```
    """)

# Auto-refresh logic
if auto_refresh:
    time.sleep(1)
    st.rerun()
