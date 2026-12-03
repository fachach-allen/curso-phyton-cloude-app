# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Windows / PowerShell, Python 3.15 (only 3.15 is installed; the README and `setup.ps1` assume it).

```powershell
.\setup.ps1                         # creates venv, installs requirements, copies .env.example -> .env
.\venv\Scripts\Activate.ps1         # activate the venv
uvicorn app.main:app --reload       # run dev server (or: fastapi dev app/main.py)
```

Server runs at http://127.0.0.1:8000 (docs at `/docs`). There is no test suite, linter or build step configured.

# Contexto del Proyecto (Python / FastAPI)
- Entorno: Python 3.15, entorno virtual en `./venv`.
- Servidor local: `uvicorn app.main:app --reload`
- Rutas base: `/health` y `/docs` (Swagger UI).
- Git: Nunca incluir `.env` ni `venv/`. Pide confirmación antes de hacer `git commit` o `git push`.
