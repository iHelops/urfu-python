"""
Напишите код, который выводит сам себя.
Обратите внимание, что скрипт может быть расположен в любом месте.
"""

from pathlib import Path

print(Path(__file__).read_text(encoding='utf-8'), end='')
