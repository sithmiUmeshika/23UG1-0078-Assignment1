from flask import Flask, render_template_string, request, redirect, url_for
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

@app.route('/')
def index():
    tasks = load_tasks()
    
    template = '''
    <!DOCTYPE html>
    <html>
    <head><title>Task Manager - 23ug1-0078</title></head>
    <body>
        <h1>Docker Assignment - 23ug1-0078</h1>
        <h2>Multi-Service Web Application</h2>
        <form method="POST" action="/add">
            <input type="text" name="task" placeholder="Enter a task" required>
            <button type="submit">Add Task</button>
        </form>
        <h3>Tasks:</h3>
        <ul>
        {% for task in tasks %}
            <li>{{ task }}</li>
        {% endfor %}
        </ul>
        <p><strong>Services Running:</strong></p>
        <ul>
            <li>Web Service: Port 5000</li>
            <li>Persistent Volume: Connected</li>
        </ul>
    </body>
    </html>
    '''
    return render_template_string(template, tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task = request.form['task']
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)from flask import Flask, render_template_string, request, redirect, url_for
import requests
import os

app = Flask(__name__)

@app.route('/')
def index():
    try:
        # Communicate with database service
        response = requests.get('http://database:8080/tasks')
        tasks = response.json() if response.status_code == 200 else []
    except:
        tasks = []
    
    template = '''
    <!DOCTYPE html>
    <html>
    <head><title>Task Manager - 23ug1-0078</title></head>
    <body>
        <h1>Docker Assignment - 23ug1-0078</h1>
        <h2>Multi-Service Web Application</h2>
        <form method="POST" action="/add">
            <input type="text" name="task" placeholder="Enter a task" required>
            <button type="submit">Add Task</button>
        </form>
        <h3>Tasks:</h3>
        <ul>
        {% for task in tasks %}
            <li>{{ task }}</li>
        {% endfor %}
        </ul>
        <p><strong>Services Running:</strong></p>
        <ul>
            <li>Web Service: Port 5000</li>
            <li>Database Service: Port 8080</li>
            <li>Persistent Volume: Connected</li>
        </ul>
    </body>
    </html>
    '''
    return render_template_string(template, tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task = request.form['task']
    try:
        requests.post('http://database:8080/add', json={'task': task})
    except:
        pass
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
