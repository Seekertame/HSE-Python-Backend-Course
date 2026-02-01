from __future__ import annotations

from flask import Flask, jsonify, request
from dotenv import dotenv_values
from controllers import operation

app = Flask(__name__)


def get_port() -> int:
    config = dotenv_values(".env")
    raw = config.get("PORT")
    if raw is None:
        return 5000
    try:
        return int(raw)
    except ValueError:
        return 5000


@app.route("/")
def server_info():
    return "My server"


@app.route("/author")
def author():
    author_obj = {
        "name": "Byurchiev Timur",
        "course": 2,
        "age": 19,
    }
    return jsonify(author_obj)


@app.route("/sum")
def sum_route():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    return jsonify({"sum": operation(a, b)})


if __name__ == "__main__":
    app.run(debug=True, port=get_port())
