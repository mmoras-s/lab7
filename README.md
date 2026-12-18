# Статический анализ и линтеры

```bash
pip install -r requirements.txt
ruff check .
ruff format --check .
mypy src
bandit -r src -ll
pytest -q
```

Результаты до и после исправлений находятся в reports.

![Lint](https://github.com/mmoras-s/lab7/actions/workflows/lint.yml/badge.svg)
