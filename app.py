from flask import Flask, redirect
import redis
import os

app = Flask(__name__)

# Connect to Redis
redis_host = os.environ.get('REDIS_HOST', 'redis')
redis_port = int(os.environ.get('REDIS_PORT', 6379))
r = redis.Redis(host=redis_host, port=redis_port, db=0)

@app.route('/')
def index():
    count = r.incr('hits')
    return f'Hello World! This page has been visited {count} times.'

@app.route('/reset')
def reset():
    r.set('hits', 0)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)from flask import Flask, redirect
import redis
import os

app = Flask(__name__)

# Connect to Redis
redis_host = os.environ.get('REDIS_HOST', 'redis')
redis_port = int(os.environ.get('REDIS_PORT', 6379))
r = redis.Redis(host=redis_host, port=redis_port, db=0)

@app.route('/')
def index():
    count = r.incr('hits')
    return f'Hello World! This page has been visited {count} times.'

@app.route('/reset')
def reset():
    r.set('hits', 0)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)from flask import Flask, redirect
import redis
import os

app = Flask(__name__)

# Connect to Redis
redis_host = os.environ.get('REDIS_HOST', 'redis')
redis_port = int(os.environ.get('REDIS_PORT', 6379))
r = redis.Redis(host=redis_host, port=redis_port, db=0)

@app.route('/')
def index():
    count = r.incr('hits')
    return f'Hello World! This page has been visited {count} times.'

@app.route('/reset')
def reset():
    r.set('hits', 0)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
