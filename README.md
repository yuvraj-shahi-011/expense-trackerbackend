
# Expense Tracker Backend (Flask)

This is the Flask backend API for the Expense Tracker project.

## Features
- REST API with endpoints for CRUD operations
- Uses SQLite for persistent data storage
- Supports CORS (so frontend hosted on Netlify can connect)

## API Endpoints
- `GET /api/expenses` – Retrieve all expenses
- `POST /api/expenses` – Add a new expense
- `PUT /api/expenses/<id>` – Update an expense
- `DELETE /api/expenses/<id>` – Delete an expense

## Deployment (Render or Railway)
1. Push this folder to a GitHub repo.
2. Create a new **Web Service** on [Render.com](https://render.com).
3. Set:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
4. After deployment, you’ll get a URL like `https://your-app-name.onrender.com`.
5. Use that URL in your frontend JavaScript as `API_BASE`.
