"""
Simple HTTP API Server for Home Security Sensors
This provides a REST API endpoint that the Streamlit app can poll for sensor data

Run with: python api_server_example.py
API will be available at: http://localhost:5000/api/sensors

For production, use a proper WSGI server like gunicorn:
gunicorn -w 4 -b 0.0.0.0:5000 api_server_example:app
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import random
import time
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for Streamlit app

# Simulated sensor data storage
sensor_data = {
    'motion': 0,
    'door': 'Closed',
    'temperature': 22.0,
    'smoke': 0,
    'humidity': 50.0,
    'last_update': datetime.now().isoformat()
}

# Sensor status tracking
sensor_status = {
    'motion': True,
    'door': True,
    'temperature': True,
    'smoke': True,
    'humidity': True
}

def generate_simulated_data():
    """Generate realistic simulated sensor data"""
    return {
        'motion': random.choice([0, 0, 0, 1]),
        'door': random.choice(['Closed', 'Closed', 'Closed', 'Open']),
        'temperature': round(random.uniform(18, 28), 1),
        'smoke': random.choice([0] * 99 + [1]),
        'humidity': round(random.uniform(40, 60), 1),
        'last_update': datetime.now().isoformat()
    }

@app.route('/')
def index():
    """API documentation"""
    return jsonify({
        'name': 'Home Security IoT API',
        'version': '1.0',
        'endpoints': {
            'GET /api/sensors': 'Get all sensor data',
            'GET /api/sensors/<sensor_name>': 'Get specific sensor data',
            'POST /api/sensors': 'Update sensor data (from IoT devices)',
            'GET /api/status': 'Get system status',
            'GET /health': 'Health check endpoint'
        }
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

@app.route('/api/status')
def get_status():
    """Get system and sensor status"""
    return jsonify({
        'system': 'online',
        'sensors': sensor_status,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/sensors', methods=['GET'])
def get_all_sensors():
    """Get all sensor data"""
    # In simulation mode, generate new data
    if request.args.get('mode') == 'simulated':
        global sensor_data
        sensor_data = generate_simulated_data()
    
    return jsonify(sensor_data)

@app.route('/api/sensors/<sensor_name>', methods=['GET'])
def get_sensor(sensor_name):
    """Get specific sensor data"""
    if sensor_name in sensor_data:
        return jsonify({
            'sensor': sensor_name,
            'value': sensor_data[sensor_name],
            'timestamp': sensor_data['last_update']
        })
    else:
        return jsonify({'error': 'Sensor not found'}), 404

@app.route('/api/sensors', methods=['POST'])
def update_sensors():
    """Update sensor data (called by IoT devices)"""
    try:
        data = request.get_json()
        
        # Validate and update sensor data
        if 'motion' in data:
            sensor_data['motion'] = int(data['motion'])
        if 'door' in data:
            sensor_data['door'] = data['door']
        if 'temperature' in data:
            sensor_data['temperature'] = float(data['temperature'])
        if 'smoke' in data:
            sensor_data['smoke'] = int(data['smoke'])
        if 'humidity' in data:
            sensor_data['humidity'] = float(data['humidity'])
        
        sensor_data['last_update'] = datetime.now().isoformat()
        
        return jsonify({
            'status': 'success',
            'message': 'Sensor data updated',
            'data': sensor_data
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

@app.route('/api/sensors/<sensor_name>', methods=['POST'])
def update_sensor(sensor_name):
    """Update specific sensor data"""
    try:
        data = request.get_json()
        
        if sensor_name not in sensor_data:
            return jsonify({'error': 'Sensor not found'}), 404
        
        if 'value' not in data:
            return jsonify({'error': 'Missing value field'}), 400
        
        sensor_data[sensor_name] = data['value']
        sensor_data['last_update'] = datetime.now().isoformat()
        
        return jsonify({
            'status': 'success',
            'sensor': sensor_name,
            'value': sensor_data[sensor_name]
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

@app.route('/api/sensors/status/<sensor_name>', methods=['POST'])
def update_sensor_status(sensor_name):
    """Update sensor connection status"""
    try:
        data = request.get_json()
        
        if sensor_name not in sensor_status:
            return jsonify({'error': 'Sensor not found'}), 404
        
        if 'online' not in data:
            return jsonify({'error': 'Missing online field'}), 400
        
        sensor_status[sensor_name] = bool(data['online'])
        
        return jsonify({
            'status': 'success',
            'sensor': sensor_name,
            'online': sensor_status[sensor_name]
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

# Example: Simulate sensor updates in background (for testing)
def simulate_sensor_updates():
    """Background task to simulate sensor updates"""
    import threading
    
    def update_loop():
        while True:
            time.sleep(5)  # Update every 5 seconds
            global sensor_data
            sensor_data = generate_simulated_data()
    
    thread = threading.Thread(target=update_loop, daemon=True)
    thread.start()

if __name__ == '__main__':
    print("=" * 60)
    print("🏠 Home Security IoT API Server")
    print("=" * 60)
    print("\nStarting server...")
    print("API available at: http://localhost:5000")
    print("\nEndpoints:")
    print("  GET  /api/sensors              - Get all sensor data")
    print("  GET  /api/sensors/<name>       - Get specific sensor")
    print("  POST /api/sensors              - Update sensor data")
    print("  GET  /api/status               - Get system status")
    print("  GET  /health                   - Health check")
    print("\nExample usage:")
    print("  curl http://localhost:5000/api/sensors")
    print("  curl http://localhost:5000/api/sensors?mode=simulated")
    print("\nPress Ctrl+C to stop")
    print("=" * 60)
    
    # Start simulation (optional)
    # simulate_sensor_updates()
    
    # Run Flask app
    app.run(host='0.0.0.0', port=5000, debug=True)
