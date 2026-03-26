from flask import Flask, jsonify
import psutil

app = Flask(__name__)

@app.route('/stats')
def stats():
    return jsonify({
        "cpu": psutil.cpu_percent(),
        "mem": psutil.virtual_memory().percent,
        "os": "Linux Hostinger VM"
    })

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001)
