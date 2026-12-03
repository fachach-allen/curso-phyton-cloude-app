# 1-python-app

API base con FastAPI + Uvicorn (Python 3.15.1), organizada por capas.

## Estructura del proyecto

```
1-python-app/
├── app/
│   ├── __init__.py
│   ├── main.py              # Crea la app FastAPI y registra routers/endpoints
│   ├── config.py            # Lee variables del .env (clase Settings)
│   ├── routers/             # Endpoints HTTP (controladores)
│   │   ├── health.py
│   │   └── greetings.py     # GET /api/greetings
│   ├── services/            # Lógica de negocio y conexión con Claude
│   │   └── anthropic_service.py
│   ├── repositories/        # Acceso a datos (vacío por ahora)
│   ├── models/              # Modelos (health.py)
│   └── schemas/             # Esquemas Pydantic (greeting.py)
├── requirements.txt         # Dependencias
├── setup.ps1                # Script de instalación para Windows
├── .env.example             # Plantilla de variables de entorno
└── .gitignore
```

## Dependencias (`requirements.txt`)

| Paquete | Para qué sirve |
|---|---|
| `fastapi[standard]` | Framework web; incluye el comando `fastapi` y extras útiles |
| `uvicorn` | Servidor ASGI que ejecuta la aplicación |
| `python-dotenv` | Carga las variables del archivo `.env` |
| `anthropic` | SDK oficial para usar la API de Claude |

## Instalación (Windows / PowerShell)

Con el script:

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

Después edita `.env` y completa `ANTHROPIC_API_KEY` (nunca subas ese archivo a Git).

### Activar el entorno virtual

```powershell
.\venv\Scripts\Activate.ps1
```

Si PowerShell bloquea el script, ejecuta una vez:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Para salir del entorno: `deactivate`.

## Encender el servidor

Con el entorno activado:

```powershell
uvicorn app.main:app --reload
```

`--reload` reinicia el servidor al guardar cambios (solo para desarrollo). Alternativa:

```powershell
fastapi dev app/main.py
```

El servidor queda en http://127.0.0.1:8000 y la documentación interactiva en http://127.0.0.1:8000/docs.

## Endpoints

| Método | Ruta | Respuesta | Tipo |
|---|---|---|---|
| GET | `/health` | `{"status": "ok"}` | JSON |
| GET | `/api/greetings` | `¡Hola Mundo desde FastAPI!` | Texto plano (`text/plain`) |

Ejemplos:

```powershell
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/api/greetings
```
