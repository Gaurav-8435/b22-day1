# b22-day1

A small Flask web application.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
flask --app app run
```

Open <http://127.0.0.1:5000>. The health endpoint is available at
<http://127.0.0.1:5000/health>.

## Run with Docker

```powershell
docker build -t b22-day1 .
docker run --rm -p 5000:5000 b22-day1
```

## Test

```powershell
python -m unittest
```
