"""
Реализуйте приложение для учёта финансов, умеющее запоминать, сколько денег было потрачено за день,
а также показывать затраты за отдельный месяц и за целый год.

В программе должно быть три endpoints:

/add/<date>/<int:number> — сохранение информации о совершённой в рублях трате за какой-то день;
/calculate/<int:year> — получение суммарных трат за указанный год;
/calculate/<int:year>/<int:month> — получение суммарных трат за указанные год и месяц.

Дата для /add/ передаётся в формате YYYYMMDD, где YYYY — год, MM — месяц (от 1 до 12), DD — число (от 01 до 31).
Гарантируется, что переданная дата имеет такой формат и она корректна (никаких 31 февраля).
"""

from flask import Flask

app = Flask(__name__)

year_totals: dict[int, int] = {}
month_totals: dict[tuple[int, int], int] = {}


@app.route("/add/<date>/<int:number>")
def add(date: str, number: int) -> str:
    year = int(date[:4])
    month = int(date[4:6])

    year_totals[year] = year_totals.get(year, 0) + number
    month_key = (year, month)
    month_totals[month_key] = month_totals.get(month_key, 0) + number

    return f"Добавлено: {number} руб. на дату {date}"


@app.route("/calculate/<int:year>")
def calculate_year(year: int) -> str:
    return str(year_totals.get(year, 0))


@app.route("/calculate/<int:year>/<int:month>")
def calculate_month(year: int, month: int) -> str:
    if month < 1 or month > 12:
        return "Ошибка: месяц должен быть в диапазоне от 1 до 12"
    return str(month_totals.get((year, month), 0))


if __name__ == "__main__":
    app.run(debug=True)
