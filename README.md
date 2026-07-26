# Python скрипт для анализа лог-файлов формата "INFO: User logged in"

## Запуск

Для анализа необходимо запустить файл analyzer.py(команда python analyzer.py в терминале), app.log(файл с логами) должен находиться рядом с analyzer.py, в корне проекта.


## Пример входных данных(app.log)
```
INFO: User logged in
ERROR: Database connection failed
WARNING: Cache expired
ERROR: Invalid token
INFO: Request processed
```
## Пример выходных данных(report.json)
```
{
  "INFO": 2,
  "ERROR": 2,
  "WARNING": 1
}
```
## Планы

- Разбиение на функции
- Обработка ошибок с try/except
- Экспорт в формат csv
