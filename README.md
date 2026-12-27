# ZapMenu 🍽️ — Restaurant Menu with AI Chat Assistant

A full-stack app with a React + Bootstrap frontend, a Django REST API backend, MySQL database, and a Google Gemini-powered menu assistant.

![ZapMenu Screenshot](screenshot.png)

---

## Tech Stack

| Layer    | Technology                          |
|----------|-------------------------------------|
| Frontend | React 18 (Vite), Bootstrap 5, Axios |
| Backend  | Python 3.11, Django 5, DRF          |
| Database | MySQL 8                             |
| AI       | Google Gemini API (Gemini 2.0 Flash)|

---

## Prerequisites

- Python 3.10+
- Node.js 18+
- MySQL 8 running locally
- A [Google Gemini API key](https://aistudio.google.com/apikey) for generative chat (optional; menu-aware fallback works without it)

---

## Backend Setup

```bash
# 1. Create the MySQL database
mysql -u root -p -e "CREATE DATABASE zap_menu CHARACTER SET utf8mb4;"

# 2. Enter the backend folder
cd backend

# 3. Create and activate virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Configure environment
# Edit backend/.env and fill in your values:
#   DB_PASSWORD=<your mysql root password>
#   GEMINI_API_KEY=<your Gemini API key from https://aistudio.google.com/apikey>

# 6. Run migrations
python manage.py migrate

# 7. Seed menu data (23 items)
python manage.py seed_menu

# 8. Start the server
python manage.py runserver
```

Backend runs on **http://127.0.0.1:8000**

### API Endpoints

| Method | URL          | Description                     |
|--------|--------------|---------------------------------|
| GET    | /api/menu/   | Returns all 23 menu items       |
| POST   | /api/chat/   | AI suggestion for a user query  |

---

## Frontend Setup

```bash
# In a new terminal
cd frontend
npm install
npm run dev
```

Frontend runs on **http://localhost:5173**

No separate proxy config needed — Vite proxies `/api/*` to Django automatically.

---

## Environment Variables (backend/.env)

```env
SECRET_KEY=django-insecure-your-secret-key
DEBUG=True
DB_NAME=zap_menu
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=127.0.0.1
DB_PORT=3306
GEMINI_API_KEY=your_gemini_api_key
```

---

## Database

The app uses a single table `menu_items`. Run the migration then seed:

```bash
python manage.py migrate
python manage.py seed_menu
```

Or import directly via SQL:

```bash
mysql -u root -p zap_menu < seed_menu.sql
```

---

## Features

- ✅ 23 seeded menu items across 4 categories
- ✅ Conversational AI chat assistant (Google Gemini; requires `GEMINI_API_KEY`)
- ✅ Menu-aware local responses when no Gemini API key is configured
- ✅ Yellow glow highlight on AI-suggested cards
- ✅ Cart with localStorage persistence
- ✅ Category filter buttons (Stretch Goal)
- ✅ "Suggested by AI" badge (Stretch Goal)
- ✅ "Clear chat" button (Stretch Goal)
- ✅ Graceful fallback on LLM JSON parse error
- ✅ Responsive layout (3-col desktop → 2-col tablet → 1-col mobile)
