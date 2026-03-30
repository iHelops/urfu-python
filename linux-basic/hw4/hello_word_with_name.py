"""
Реализуйте endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!».
Вместо хорошей пятницы endpoint должен уметь желать хорошего дня недели в целом, на русском языке.

Пример запроса, сделанного в субботу:

/hello-world/Саша  →  Привет, Саша. Хорошей субботы!
"""

from datetime import datetime

from flask import Flask

app = Flask(__name__)

WEEKDAYS_GENITIVE: tuple[str, ...] = (
    "понедельника",
    "вторника",
    "среды",
    "четверга",
    "пятницы",
    "субботы",
    "воскресенья",
)


@app.route('/hello-world/<name>')
def hello_world(name: str) -> str:
    weekday_index = datetime.today().weekday()
    weekday_name = WEEKDAYS_GENITIVE[weekday_index]
    return f'Привет, {name}. Хорошей {weekday_name}!'


if __name__ == '__main__':
    app.run(debug=True)