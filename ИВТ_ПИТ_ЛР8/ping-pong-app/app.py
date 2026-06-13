import os
from flask import Flask, jsonify

app = Flask(__name__)


PORT = int(os.environ.get('PORT', 5000))
PONG_MESSAGE = os.environ.get('PONG_MESSAGE', 'Pong!')
INSTANCE_NAME = os.environ.get('INSTANCE_NAME', 'default')

@app.route('/')
def index():
    return f'<h1>Ping! → {PONG_MESSAGE}</h1><p>Instance: {INSTANCE_NAME}</p>'

@app.route('/ping')
def ping():
    return jsonify({
        'request': 'Ping',
        'response': PONG_MESSAGE,
        'instance': INSTANCE_NAME,
        'port': PORT
    })

@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'instance': INSTANCE_NAME})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT)
