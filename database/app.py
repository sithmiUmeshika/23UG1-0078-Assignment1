nano app.py
from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)
DATA_FILE = '/data/tasks.json'

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    os.makedirs('/data', exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        json.dump(tasks, f)

@app.route('/tasks')
def get_tasks():
    tasks = load_tasks()
    return jsonify(tasks)

@app.route('/add', methods=['POST'])
def add_task():
    data = request.json
    tasks = load_tasks()
    tasks.append(data['task'])
    save_tasks(tasks)
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)
DATA_FILE = '/data/tasks.json'

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    os.makedirs('/data', exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        json.dump(tasks, f)

@app.route('/tasks')
def get_tasks():
    tasks = load_tasks()
    return jsonify(tasks)

@app.route('/add', methods=['POST'])
def add_task():
    data = request.json
    tasks = load_tasks()
    tasks.append(data['task'])
    save_tasks(tasks)
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
