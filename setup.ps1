# Crea el entorno virtual con Python 3.15 e instala dependencias
py -3.15 -m venv venv
.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
Write-Host "Listo. Ejecuta: .\venv\Scripts\Activate.ps1 ; fastapi dev app/main.py"
