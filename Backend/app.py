
from flask import Flask, request, jsonify
from business import get_data

app = Flask(__name__)

# Home route
@app.route('/')
def hello_world():
    return 'hello, world'


# Existing API route
@app.route('/api', methods=['GET'])
def api():

    data = get_data()

    return jsonify({
        'data': data
    })


# New signup form submission route
@app.route('/submit', methods=['POST'])
def submit():

    try:
        # Receive JSON data from Express
        data = request.get_json()

        if not data:
            return jsonify({
                'message': 'No data received'
            }), 400

        # Extract form data
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '')

        # Validate data
        if not name or not email or not password:
            return jsonify({
                'message': 'All fields are required'
            }), 400

        if '@' not in email:
            return jsonify({
                'message': 'Invalid email address'
            }), 400

        if len(password) < 8:
            return jsonify({
                'message': 'Password must contain at least 8 characters'
            }), 400

        # Process received data
        print("New user registration received")
        print("Name:", name)
        print("Email:", email)

        return jsonify({
            'message': 'Registration successful!',
            'status': 'success'
        }), 200

    except Exception as error:
        print("Error:", error)

        return jsonify({
            'message': 'Internal Server Error'
        }), 500


if __name__ == '__main__':
    app.run(
        port=8000,
        host='0.0.0.0',
        debug=True
    )
