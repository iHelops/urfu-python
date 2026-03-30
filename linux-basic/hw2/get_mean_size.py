"""
Удобно направлять результат выполнения команды напрямую в программу с помощью конвейера (pipe):

$ ls -l | python3 get_mean_size.py

Напишите функцию get_mean_size, которая на вход принимает результат выполнения команды ls -l,
а возвращает средний размер файла в каталоге.
"""

import sys


def get_mean_size(ls_output: str) -> float:
    total_size = 0
    files_count = 0

    for line in ls_output.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("total"):
            continue

        columns = line.split()
        if len(columns) < 5:
            continue

        try:
            file_size = int(columns[4])
        except ValueError:
            continue

        total_size += file_size
        files_count += 1

    if files_count == 0:
        return 0.0

    return total_size / files_count


if __name__ == '__main__':
    data: str = sys.stdin.read()
    mean_size: float = get_mean_size(data)
    print(mean_size)
