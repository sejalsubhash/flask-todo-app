from flask import Flask, jsonify, render_template
import json

app = Flask(__name__)

with open('data.json') as f:
    data = json.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api')
def api():
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)