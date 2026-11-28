
[![CI](https://github.com/GeorgeSaf/python-project-50/actions/workflows/ci.yml/badge.svg)](https://github.com/GeorgeSaf/python-project-50/actions/workflows/ci.yml)


# Вычислитель отличий (Python)

[![hexlet-check](https://github.com/GeorgeSaf/python-project-50/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/GeorgeSaf/python-project-50/actions)

В этом проекте отрабатывается работа с коллекциями. Изучаются способы построения и обхода деревьев. Вы познакомитесь с разными форматами данных (JSON, YAML), научитесь их парсить и формировать. Начнете писать тесты (pytest) и освоите разработку через них. Познакомитесь с непрерывной интеграцией (CI) и элементами экстремального программирования (XP)

Учебный проект Хекслета: https://ru.hexlet.io/programs/python
Как это должно работать: https://asciinema.org/a/Pe6QypnLEmFWssNAjCOJN1iii

## Стек

- Python

## Установка

<!-- Опишите установку: клонирование, зависимости, переменные окружения -->

```bash
git clone https://github.com/GeorgeSaf/python-project-50.git
cd python-project-50
```

## Использование

<!-- Добавьте примеры запуска и запись asciinema — именно это смотрит работодатель -->

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.



## Демонстрация Gendiff — сравнение JSON-файлов

Запись сборки и запуска утилиты Gendiff, сравнения двух JSON-файлов и использования публичной функции `generate_diff()`.

[![Демонстрация Gendiff](https://asciinema.org/a/S6yHB3R6k3zs8AW7.svg)](https://asciinema.org/a/S6yHB3R6k3zs8AW7)

## Демонстрация сравнения YAML-файлов

Сравнение конфигурационных файлов в форматах YAML и JSON, включая использование функции `generate_diff()`.

[![Демонстрация Gendiff YAML](https://asciinema.org/a/ZtbHe6mzREiXuPZa.svg)](https://asciinema.org/a/ZtbHe6mzREiXuPZa)

## Recursive comparison (stylish)

Comparison of nested JSON and YAML files using the default stylish formatter.

[![Recursive Gendiff demo](https://asciinema.org/a/0SFO795q94MFlDZp.svg)](https://asciinema.org/a/0SFO795q94MFlDZp)

## Plain output format

Comparison of nested JSON and YAML files using the plain formatter.

[![Plain format demo](https://asciinema.org/a/6RhT6WZ1GqWGFJq3.svg)](https://asciinema.org/a/6RhT6WZ1GqWGFJq3)

## JSON output format

Structured JSON output for recursive comparison of JSON and YAML configuration files.

[![JSON format demo](https://asciinema.org/a/6qrlQfExCOZ6CvuA.svg)](https://asciinema.org/a/6qrlQfExCOZ6CvuA)
