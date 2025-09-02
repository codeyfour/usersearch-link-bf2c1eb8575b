from flask import Flask, render_template, jsonify, request, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/static/<path:path>')
def send_static(path):
    return send_from_directory('static', path)

@app.route('/api/search', methods=['POST'])
def search_api():
    data = request.json
    search_type = data.get('type')
    query = data.get('query')
    
    # This is a placeholder for actual OSINT API integration
    # In production, you would integrate with actual APIs here
    result = {
        'status': 'success',
        'message': f'Search initiated for {search_type}: {query}',
        'note': 'This is a frontend-only implementation. Backend API integration required for actual searches.'
    }
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)