"""
Напишите GET-эндпоинт /ps, который принимает на вход аргументы командной строки,
а возвращает результат работы команды ps с этими аргументами.
Входные значения эндпоинт должен принимать в виде списка через аргумент arg.

Например, для исполнения команды ps aux запрос будет следующим:

/ps?arg=a&arg=u&arg=x
"""

from flask import Flask
from flask import request
import shlex
import subprocess

app = Flask(__name__)


@app.route("/ps", methods=["GET"])
def ps() -> str:
    args = request.args.getlist("arg")
    safe_args = [shlex.quote(arg) for arg in args]
    command = shlex.split(f"ps {' '.join(safe_args)}")

    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        return f"<pre>{result.stderr}</pre>", 400

    return f"<pre>{result.stdout}</pre>"


if __name__ == "__main__":
    app.run(debug=True)
