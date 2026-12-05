from flask import Flask
import redis

app = Flask(__name__)
r = redis.Redis(host='hitcount', port=6379)

@app.get('/healthz')
def healthz():
    return "ok\n"

@app.get('/hits')
def get_hits():
    hits = r.incr('hits')
    return f"hits: {hits}\n"

@app.get('/reset')
def reset_hits():
    r.set('hits', 0)
    return "hits reset\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)