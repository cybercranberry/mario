from flask import Flask, request, render_template_string
import os

app = Flask(__name__)
UPLOAD_PATH = "static/latest.png"

os.makedirs("static", exist_ok=True)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Incoming Screenshots</title>
    <meta http-equiv="refresh" content="30">
</head>
<body>
    <h1>Latest Screenshot</h1>
    {% if exists %}
        <img src="/static/latest.png" width="700">
    {% else %}
        <p>No screenshot uploaded yet.</p>
    {% endif %}
</body>
</html>
"""

@app.route("/")
def index():
    exists = os.path.exists(UPLOAD_PATH)
    return render_template_string(HTML, exists=exists)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    file.save(UPLOAD_PATH)
    return "OK"

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
