import os
import random
import re
from datetime import datetime, timedelta
from flask import Flask

app = Flask(__name__)

CAR_BRANDS = ["Chevrolet", "Renault", "Ford", "Lada"]
CAT_BREEDS = [
    "корниш-рекс",
    "русская голубая",
    "шотландская вислоухая",
    "мейн-кун",
    "манчкин",
]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, "war_and_peace.txt")


def get_book_words():
    with open(BOOK_FILE, encoding="utf-8") as book:
        text = book.read().lower()
    return re.findall(r"[а-яёa-z]+", text)


BOOK_WORDS = get_book_words()


@app.route('/hello_world')
def hello_world():
    return "Привет, мир!"


@app.route('/cars')
def cars():
    return ", ".join(CAR_BRANDS)


@app.route('/cats')
def cats():
    return random.choice(CAT_BREEDS)


@app.route('/get_time/now')
def get_time_now():
    current_time = datetime.now()
    return f"Точное время: {current_time}"


@app.route('/get_time/future')
def get_time_future():
    current_time_after_hour = datetime.now() + timedelta(hours=1)
    return f"Точное время через час будет {current_time_after_hour}"


@app.route('/get_random_word')
def get_random_word():
    return random.choice(BOOK_WORDS)


@app.route('/counter')
def counter():
    counter.visits += 1
    return str(counter.visits)


counter.visits = 0


if __name__ == '__main__':
    app.run(debug=True)
