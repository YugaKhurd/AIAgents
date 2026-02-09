from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello_world():
    return jsonify({'message': 'Hello, World!'})

@app.route('/api/hello')
def api_hello():
    return jsonify({'message': 'Hello, World from API!'})

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)

