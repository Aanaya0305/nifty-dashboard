from flask import Flask, send_from_directory, jsonify, render_template
import json, os

app = Flask(__name__, static_folder='static', template_folder='templates')

@app.route('/api/data')
def api_data():
    path = os.path.join(app.root_path, 'sample_oi.json')
    try:
        with open(path, 'r') as f:
            data = json.load(f)
    except Exception as e:
        data = {"error":"no data","message":str(e)}
    return jsonify(data)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory(app.static_folder, filename)

if __name__ == "__main__":
    app.run(debug=True)
