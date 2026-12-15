from flask import Flask
from urllib.request import urlopen

app = Flask(__name__)

@app.get('/healthz')
def healthz():
    return 'ok\n'

@app.get('/')
def index():
    hits = urlopen('http://api:8080/hits', timeout=5).read().decode()
    return f'Hello from the web pod! I have been seen {hits} times.\n'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)