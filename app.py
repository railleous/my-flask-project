import json
from pathlib import Path

from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Backend data file, located next to this script
DATA_FILE = Path(__file__).parent / "data.json"


@app.route("/api")
def api():
    """Read the JSON list from the backend file and return it."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return jsonify({"error": "Data file not found"}), 500
    except json.JSONDecodeError:
        return jsonify({"error": "Data file contains invalid JSON"}), 500

    return jsonify(data)

@app.route("/todo")
def todo():
    return render_template("todo.html")


if __name__ == "__main__":
    app.run(debug=True)