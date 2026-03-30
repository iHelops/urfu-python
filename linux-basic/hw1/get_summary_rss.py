"""
С помощью команды ps можно посмотреть список запущенных процессов.
С флагами aux эта команда выведет информацию обо всех процессах, запущенных в системе.

Запустите эту команду и сохраните выданный результат в файл:

$ ps aux > output_file.txt

Столбец RSS показывает информацию о потребляемой памяти в байтах.

Напишите функцию get_summary_rss, которая на вход принимает путь до файла с результатом выполнения команды ps aux,
а возвращает суммарный объём потребляемой памяти в человекочитаемом формате.
Это означает, что ответ надо перевести в байты, килобайты, мегабайты и так далее.
"""

from __future__ import annotations


RSS_COLUMN_INDEX = 5
UNITS: tuple[str, ...] = ("B", "KB", "MB", "GB", "TB", "PB")


def _to_human_readable(size_in_bytes: int) -> str:
    size = float(size_in_bytes)
    unit_index = 0
    while size >= 1024 and unit_index < len(UNITS) - 1:
        size /= 1024
        unit_index += 1

    if unit_index == 0:
        return f"{int(size)} {UNITS[unit_index]}"
    return f"{size:.2f} {UNITS[unit_index]}"


def get_summary_rss(ps_output_file_path: str) -> str:
    total_kib = 0

    with open(ps_output_file_path, encoding="utf-8") as output_file:
        for line in output_file.readlines()[1:]:
            columns = line.split()
            if len(columns) <= RSS_COLUMN_INDEX:
                continue

            try:
                total_kib += int(columns[RSS_COLUMN_INDEX])
            except ValueError:
                continue

    total_bytes = total_kib * 1024
    return _to_human_readable(total_bytes)


if __name__ == '__main__':
    path: str = './hw1/output_file.txt'
    summary_rss: str = get_summary_rss(path)
    print(summary_rss)
