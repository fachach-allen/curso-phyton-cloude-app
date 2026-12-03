# 1-python-app

API base con FastAPI + Uvicorn (Python 3.15.1).

## Instalación (Windows / PowerShell)

```powershell
.\setup.ps1
```

O manualmente:

```powershell
py -3.15 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

## Ejecutar

```powershell
fastapi dev app/main.py
# o
uvicorn app.main:app --reload
```

Prueba: http://127.0.0.1:8000/health
