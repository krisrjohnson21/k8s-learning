from flask import Flask

app = Flask(__name__)
hits = 0

@app.get('/healthz')
def healthz():
    return "ok\n"

@app.get('/hits')
def get_hits():
    global hits
    hits += 1
    return f"hits: {hits}\n"

@app.get('/reset')
def reset_hits():
    global hits
    hits = 0
    return "hits reset\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)