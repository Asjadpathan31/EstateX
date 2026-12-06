# EstateX — Real Estate Prototype

EstateX is an earlier React + Flask real-estate application. It is a smaller prototype than [EstateX Light](https://github.com/Asjadpathan31/EstateX-light), but this repository does contain its own Flask backend source.

## Project structure

- `app/` — Flask application factory, configuration, models, auth and property routes
- `run.py` — Flask entry point and local database table initialization
- `requirements.txt` — Python backend dependencies
- `frontend/` — React 19 + Vite frontend
- `backend` — legacy Git submodule pointer; the active backend source is the root `app/` package

## Run locally

### Backend

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

The API starts at `http://127.0.0.1:5000`. The health endpoint is `/api/health`.

### Frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Vite serves the frontend and proxies `/api` to the local Flask server. To point it at a hosted API, set `VITE_API_URL` to the full API base URL ending in `/api`.

## Free deployment blueprint

`render.yaml` defines a free Render Flask service and a free static frontend. To provision it, connect this repository to a Render account and create a Blueprint deployment. The blueprint is configuration, not proof of a live deployment.

The current app defaults to SQLite. Free web-service storage may be ephemeral, so database contents can be lost after a restart or redeploy. Configure a persistent managed database and set `DATABASE_URL` before storing important data. Free services may sleep while idle.

## Current scope and limitations

- This is an early learning prototype; not every feature from EstateX Light is present here.
- The backend currently provides basic registration/login and property CRUD routes.
- Property update and delete operations are restricted to the listing owner.
- Do not use this demo for real customer data or sensitive transactions.
- Configure unique `SECRET_KEY` and `JWT_SECRET_KEY` environment values for deployments.

## Author

Asjad Pathan · [GitHub](https://github.com/Asjadpathan31) · [Portfolio](https://asjadpathan31.github.io/portfolio/)
