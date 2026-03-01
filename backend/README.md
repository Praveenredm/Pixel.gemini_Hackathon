# Backend (FastAPI + MongoDB)

## 1) Install dependencies
```bash
cd backend
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
# source .venv/bin/activate
pip install -r requirements.txt
```

## 2) Environment
`.env` is already added with:
- `MONGO_URL`
- `DB_NAME`

You can edit values in:
- `backend/.env`
- `backend/.env.example`

## 3) Run server
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 4) Test endpoints
- Root: `http://localhost:8000/`
- Health: `http://localhost:8000/api/v1/health`

