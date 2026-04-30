# ⚙️ ManufactureIQ — Full Stack Platform

Three integrated projects in one folder:

| Service | Tech | Port | Purpose |
|---------|------|------|---------|
| **backend** | Python Flask + SQLite | 5000 | REST API — Orders & Inventory |
| **frontend** | React + Vite + Tailwind | 3000 | Manufacturing Dashboard UI |
| **streamlit** | Streamlit + CrewAI + ChromaDB | 8501 | GenAI + Agentic AI Assistant |

The React frontend has an **"Open AI Assistant"** button (top-right) that opens the Streamlit app at `http://localhost:8501`.

---

## 📁 Folder Structure

```
ManufactureIQ-Full/
├── docker-compose.yml        ← Run all 3 services together
├── .env.example              ← Copy to .env, add API keys
│
├── backend/                  ← Flask REST API
│   ├── app.py
│   ├── models.py             ← Orders, Inventory models
│   ├── routes.py             ← All API endpoints
│   ├── config.py
│   ├── seed.py               ← Seed sample data
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/                 ← React + Vite UI
│   ├── Dockerfile
│   ├── nginx.conf
│   └── vite-project/
│       ├── src/
│       │   ├── App.jsx           ← Has "Open AI Assistant" button
│       │   ├── api/ApiClient.js
│       │   ├── components/       ← AppNavbar, Badge, InfoCard, Ui
│       │   └── pages/            ← UserDashboard, Orders, Inventory, Admin
│       ├── index.html
│       ├── package.json
│       └── vite.config.js
│
└── streamlit/                ← GenAI + Agentic AI
    ├── app.py                ← Tab1: Multimodal Creator, Tab2: Agent System
    ├── main.py               ← CrewAI crew runner
    ├── config.py
    ├── requirements.txt
    ├── Dockerfile
    ├── agents/               ← researcher.py, writer.py
    ├── tasks/                ← research_task.py, write_task.py
    ├── memory/               ← ChromaDB vector store
    ├── tools/
    └── utils/
```

---

## 🚀 Option A — Run with Docker (Recommended)

### Prerequisites
- Docker + Docker Compose installed

### Steps

```bash
# 1. Go into the project folder
cd ManufactureIQ-Full

# 2. Create your .env file
cp .env.example .env
# Edit .env and fill in your API keys

# 3. Build and start all services
docker compose up --build

# 4. Seed the database (first time only)
docker exec mfg-backend python seed.py
```

### Access
| App | URL |
|-----|-----|
| React Dashboard | http://localhost:3000 |
| Flask API | http://localhost:5000 |
| Streamlit AI | http://localhost:8501 |

### Stop everything
```bash
docker compose down
```

---

## 🚀 Option B — Run Locally (without Docker)

### Step 1 — Flask Backend

```bash
cd backend
pip install -r requirements.txt
python seed.py           # creates DB + sample data (first time only)
python app.py            # runs on http://localhost:5000
```

### Step 2 — React Frontend

```bash
cd frontend/vite-project
npm install
npm run dev              # runs on http://localhost:5173
```

> **Note:** For production build:
> ```bash
> npm run build
> npm run preview         # runs on http://localhost:4173
> ```

### Step 3 — Streamlit GenAI App

```bash
cd streamlit
pip install -r requirements.txt
streamlit run app.py     # runs on http://localhost:8501
```

Enter your API keys in the sidebar:
- **Groq API Key** → for Tab 1 (Multimodal Creator)
- **Stability AI Key** → for Tab 1 (image generation)
- **OpenRouter Key** → for Tab 2 (Agentic AI agents)

---

## 🌐 Deploy to Cloud

### Render.com (Free tier, easiest)

**Backend (Flask):**
```
Build Command:  pip install -r requirements.txt
Start Command:  python app.py
```

**Streamlit:**
```
Build Command:  pip install -r requirements.txt
Start Command:  streamlit run app.py --server.port $PORT --server.address 0.0.0.0
```

**Frontend (React):**
```bash
# Build locally first, then deploy dist/ folder to Render Static Site
cd frontend/vite-project
npm run build
# Upload dist/ folder
```

### Railway.app (Docker)
```bash
# From project root
railway login
railway init
railway up
```

### VPS / EC2 (Manual)
```bash
# On server, with Docker installed:
git clone <your-repo>
cd ManufactureIQ-Full
cp .env.example .env && nano .env   # fill API keys
docker compose up -d --build
docker exec mfg-backend python seed.py
```

---

## 🔑 API Keys

| Key | Where to get |
|-----|-------------|
| Groq | https://console.groq.com |
| Stability AI | https://platform.stability.ai |
| OpenRouter | https://openrouter.ai |

---

## 🔌 Flask API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/healthz | Liveness check |
| GET | /api/readyz | Readiness check |
| GET | /api/summary | Orders + inventory summary |
| GET/POST | /api/orders | List / create orders |
| PUT/DELETE | /api/orders/<id> | Update / delete order |
| GET/POST | /api/inventory | List / create inventory |
| PUT/DELETE | /api/inventory/<id> | Update / delete item |
