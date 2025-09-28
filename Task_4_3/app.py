from flask import Flask, send_from_directory, request, jsonify
import os

app = Flask(__name__)
counter = 0

# Serve index.html from the current folder
@app.route("/")
def index():
    return send_from_directory(os.getcwd(), "index.html")

# Serve script.js from the current folder
@app.route("/script.js")
def script():
    return send_from_directory(os.getcwd(), "script.js")

# POST endpoint to increment counter
@app.route("/increment", methods=["POST"])
def increment():
    global counter
    counter += 1
    return jsonify({"count": counter})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
