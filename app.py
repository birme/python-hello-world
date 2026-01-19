import os

from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
    message = os.environ.get("HELLO", "Hello World")
    return message


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
