<div align="center">
  <img src="frontend/src/assets/logo_sptr.png" alt="SPTR Logo" width="90"/>

  # Sistem Pengurusan Tahlil Raya (SPTR)

  A real-time coordination app for house-to-house Tahlil visits during Hari Raya.
  Built for a real community. 50+ users, 30 houses per day.

  [![Status](https://img.shields.io/badge/Status-In%20Development-yellow?style=flat-square)]()
  [![Vue](https://img.shields.io/badge/Vue-3.x-42b883?style=flat-square&logo=vue.js)](https://vuejs.org)
  [![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com)
  [![Supabase](https://img.shields.io/badge/Supabase-Cloud-3ecf8e?style=flat-square&logo=supabase)](https://supabase.com)
  [![Tailwind](https://img.shields.io/badge/Tailwind-3.x-38bdf8?style=flat-square&logo=tailwindcss)](https://tailwindcss.com)
</div>

---

## The Problem

Every Hari Raya, the Tahlil organiser ends up calling or WhatsApp-ing each house manually to say "we're on our way." House owners have no idea where the group is. The group has no optimised route. It's chaotic.

SPTR fixes that. One app, three roles, everyone knows what's happening in real time.

---

## What It Does

| Who | What They Get |
|---|---|
| Organiser | Dashboard to manage the route, mark houses done, broadcast location |
| Group Member | Live map view of where the group is heading next |
| House Owner | Push notification when the group is nearby, no more waiting and guessing |

---

## Stack

**Frontend** — Vue 3, Vite, Tailwind CSS, Pinia, Vue Router, Leaflet.js, Axios

**Backend** — FastAPI, Pydantic, supabase-py, Python 3.11

**Database and Auth** — Supabase (PostgreSQL, Auth, Realtime, RLS)

**Deployment** — Netlify (frontend), Render (backend), Supabase Cloud (database)

**Why this combo:**
- Supabase Realtime replaces Socket.io entirely, no separate WebSocket server needed
- Supabase Auth and RLS handle security at the DB layer, less code to maintain
- FastAPI gives auto-generated Swagger docs out of the box
- Pinia with Composition API keeps state logic clean and composable

---

## Project Structure

```
sptr/
├── frontend/
│   └── src/
│       ├── components/
│       │   ├── base/          # BaseButton, BaseCard, BaseInput, BaseBadge, BaseModal
│       │   ├── layout/        # AppHeader, AppNav, AppToast
│       │   └── domain/        # MapView, RouteList, HouseCard
│       ├── composables/       # useMap, useGeolocation, useRealtime
│       ├── stores/            # auth, group, house, notification (Pinia)
│       ├── views/             # HomeView, DashboardView, OrganiserView
│       └── services/          # Axios API calls
│
├── backend/
│   └── app/
│       ├── routers/           # Thin HTTP handlers
│       ├── services/          # Business logic
│       ├── schemas/           # Pydantic models
│       ├── dependencies/      # get_current_user, require_role
│       └── utils/             # haversine, push_notify
│
└── supabase/
    ├── migrations/            # Run in order: 001, 002, 003
    └── seeds/                 # Test data
```

---

## Running Locally

### Prerequisites

- Node.js 18+
- Python 3.11+
- A free Supabase account at [supabase.com](https://supabase.com)

### 1. Clone

```bash
git clone https://github.com/your-username/sptr.git
cd sptr
```

### 2. Supabase Setup

1. Create a new project at supabase.com
2. Go to SQL Editor and run migrations in order:
```
supabase/migrations/001_create_tables.sql
supabase/migrations/002_rls_policies.sql
supabase/migrations/003_realtime_enable.sql
```
3. Copy your `URL` and `anon key` from Project Settings

### 3. Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# Mac / Linux
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
# Fill in your Supabase credentials and generate VAPID keys below

python -c "from py_vapid import Vapid; v=Vapid(); v.generate_keys(); print(v.public_key, v.private_key)"

uvicorn app.main:app --reload --port 8000
# Swagger: http://localhost:8000/docs
```

### 4. Frontend

```bash
cd frontend
npm install
cp .env.example .env
# Fill in your Supabase URL, anon key, API base URL, and VAPID public key

npm run dev
# App: http://localhost:5173
```

---

## Environment Variables

`backend/.env`
```env
SUPABASE_URL=
SUPABASE_ANON_KEY=
SUPABASE_SERVICE_KEY=
SECRET_KEY=                   # min 32 chars
ALLOWED_ORIGINS=http://localhost:5173
VAPID_PUBLIC_KEY=
VAPID_PRIVATE_KEY=
VAPID_EMAIL=mailto:you@email.com
```

`frontend/.env`
```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_SUPABASE_URL=
VITE_SUPABASE_ANON_KEY=
VITE_VAPID_PUBLIC_KEY=
```

> Do not commit `.env` files. Already in `.gitignore`.

---

## Key API Endpoints

Full docs at `http://localhost:8000/docs` once backend is running.

| Method | Endpoint | What It Does |
|---|---|---|
| POST | `/auth/register` | Register new user |
| POST | `/auth/login` | Login |
| GET | `/auth/me` | Current user profile |
| POST | `/groups` | Create a Tahlil group |
| PATCH | `/groups/{id}/location` | Update group GPS location |
| GET | `/groups/{id}/route` | Full route with house statuses |
| GET | `/houses/nearest` | Smart route suggestion using Haversine |
| PATCH | `/houses/{id}/status` | Mark house done or skipped |
| POST | `/notifications/{house_id}` | Send push notification to house owner |

---

## Mockup / Demo

> Screenshots and screen recording coming soon. Drop them in `/assets/mockups/` and link here.

---

## What I Learned

- Supabase Realtime as a WebSocket replacement is genuinely practical for small-to-mid scale apps, much less overhead than running your own socket server
- Haversine for nearest-house routing works fine at this scale, no need to pull in a full routing engine
- RLS at the DB layer means less auth middleware to write and fewer places for bugs to hide
- Building for real users with real urgency (Hari Raya is a fixed deadline) forces prioritisation fast

---

## What Needs Improving

- No automated tests yet, Pytest for backend and Vitest for frontend are next
- Route optimisation is basic Haversine right now, TSP or a proper routing API would be better
- Offline support is missing, GPS areas in some kampung are spotty
- No admin panel yet for managing multiple groups in one season

<div align="center">
Built for the Malaysian Muslim community. Selamat Hari Raya.
</div>