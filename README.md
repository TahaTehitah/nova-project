# Nova: Mission Control API

A small Flask REST API with a space theme. We use it to practise a real team workflow: Jira tickets, Git branches, Pull Requests and automatic tests (CI).

Each member of Team Nova builds **one endpoint**. Before your first ticket, read **[CONTRIBUTING.md](CONTRIBUTING.md)**.

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate             # Windows
source .venv/bin/activate          # macOS / Linux
pip install -r requirements.txt

pytest                             # run the tests
flask --app app run                # start the API at http://127.0.0.1:5000
```

Try it: http://127.0.0.1:5000/health and http://127.0.0.1:5000/api/hello?name=Ada

## Endpoints

| Endpoint | Code |
|----------|------|
| `GET /health` | `app/features/health.py` |
| `GET /api/hello?name=Ada` | `app/features/hello.py`: **worked example** |
| `GET /api/planets/<name>` | `app/features/planet_info.py` |
| `GET /api/weight?kg=70&planet=mars` | `app/features/weight.py` |
| `GET /api/age?years=30&planet=mars` | `app/features/age.py` |
| `GET /api/light-time?km=384400` | `app/features/light_time.py` |
| `GET /api/countdown?date=2027-03-01` | `app/features/countdown.py` |
| `GET /api/convert?value=1&from=au&to=km` | `app/features/convert.py` |
| `GET /api/mission-name?seed=42` | `app/features/mission_name.py` |
| `GET /api/compare?a=earth&b=mars` | `app/features/compare.py` |
| `GET` / `POST /api/crew` | `app/features/crew.py` |

## Project layout

```
app/
  __init__.py          builds the app and loads every file in features/ (don't edit)
  planets_data.py      shared planet data and constants (don't edit)
  features/            one file per endpoint: you work in yours
tests/
  conftest.py          test setup (don't edit)
  test_<feature>.py    the tests for each endpoint. They are the spec.
pytest.ini             test settings (don't edit)
.github/workflows/     CI: runs the tests on every push
```
