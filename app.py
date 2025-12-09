from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import hashlib, requests, os, json, time

app = Flask(__name__)
CORS(app)

CONFIG = {
    'op': os.getenv('OPERATOR_CODE', 'nc88'),
    'secret_key': os.getenv('SECRET_KEY', 'bIR6i91koNHwsSMG2038pKIMbqLMNxXu'),
    'api_url': 'https://api.easytogo123.com'
}

def create_signature(params):
    sig = f"{params['mem']}{params['op']}{params['pass']}{params['prod']}{CONFIG['secret_key']}"
    return hashlib.md5(sig.encode()).hexdigest()

def api_call(endpoint, params):
    url = f"{CONFIG['api_url']}/{endpoint}"
    try:
        r = requests.post(url, json=params, timeout=60, verify=False)
        return r.json()
    except:
        return {'err': -1, 'desc': 'Connection failed'}

@app.route('/api/deposit', methods=['POST'])
def deposit():
    data = request.json
    params = {
        'op': CONFIG['op'], 'prod': int(data['prod']),
        'mem': data['mem'].lower(), 'pass': data['pass'],
        'amount': float(data['amount'])
    }
    params['sign'] = create_signature(params)
    return jsonify(api_call('deposit', params))

@app.route('/api/test')
def test():
    return jsonify({'status': 'OK', 'ready': True})

@app.route('/')
def home():
    return '''
    <h1>🚀 EasyToGo nc88 - Railway Ready</h1>
    <p>Deploy สำเร็จ! ไป <a href="https://railway.app">Railway</a></p>
    '''

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
