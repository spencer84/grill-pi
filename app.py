from flask import Flask, render_template, request, jsonify
import json
import time

app = Flask(__name__)

# Store the current value (in a real app, you might use a database)
current_value = 50


@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template("index.html", current_value=current_value)

@app.route('/set_value', methods=['POST'])
def set_value():
    """Handle the POST request to set the value"""
    global current_value
    
    try:
        # Get JSON data from request
        data = request.get_json()
        
        if not data or 'value' not in data:
            return jsonify({'error': 'No value provided'}), 400
        
        value = data['value']
        
        # Validate the value
        if not isinstance(value, (int, float)):
            return jsonify({'error': 'Value must be a number'}), 400
        
        if value < 0 or value > 100:
            return jsonify({'error': 'Value must be between 0 and 100'}), 400
        
        # Store the value (in a real app, you might save to database)
        current_value = int(value)
        
        # Log the received value
        print(f"Received value: {current_value}")
        
        # You can add your custom logic here
        # For example:
        # - Save to database
        # - Send to another service
        # - Trigger some action
        # - Update configuration
        
        return jsonify({
            'message': 'Value updated successfully',
            'value': current_value
        }), 200
        
    except Exception as e:
        print(f"Error processing request: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/get_value', methods=['GET'])
def get_value():
    """Optional: Get the current value"""
    return jsonify({'value': current_value}), 200

@app.route('/get_temperature', methods=['GET'])
def get_temperature():
    """Optional: Get the current value"""
    return jsonify({
                'temperature': 20,
                'unit': 'celsius',
                'timestamp': time.time()
            }), 200

if __name__ == '__main__':
    # Run the Flask app
    print("Starting Flask server...")
    print("Visit http://localhost:6969 to use the application")
    app.run(debug=True, host='0.0.0.0', port=6969)