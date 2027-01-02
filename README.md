# ClosetTracker

**Shop smarter. Wear more. Make every purchase count.**

![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Next.js](https://img.shields.io/badge/Next.js-Frontend-black)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)

ClosetTracker is a digital wardrobe project in early development. The goal is to help people rediscover what they own, see what they actually wear, and decide which purchases are worth making.

## The Story Behind ClosetTracker

As a self-proclaimed shopping addict and fashion enthusiast, I've accumulated quite the wardrobe over the years. Yet, despite having a closet full of clothes, I still find myself thinking, "I have nothing to wear."

Before buying another pair of jeans, I wanted to know how often I wore the pairs I already owned. That question inspired ClosetTracker, a passion project that combines my love for fashion with my interest in software engineering.

## Planned Features

- **Digital wardrobe** — Add photos and purchase details, then search and filter your clothes.
- **Wear tracking** — Log when you wear each item and see which pieces you reach for most.
- **Spending insights** — Track wardrobe spending and compare purchases by cost per wear.
- **Closet clean-out** — Find rarely worn pieces and decide what to keep, donate, or sell.
- **Personal accounts** — Keep your wardrobe private and accessible across devices.

### Cost per Wear

**Cost per wear = purchase price ÷ number of wears**

An $80 pair of jeans worn 40 times costs $2 per wear. A $250 jacket worn five times costs $50 per wear. Until the first wear, ClosetTracker will show **N/A**.

## Current Status and Project Structure

- [`frontend/`](./frontend/) contains the working Next.js starter page with React, TypeScript, and Tailwind CSS.
- [`backend/`](./backend/) contains a FastAPI application managed with uv. It includes a health endpoint, interactive API documentation, and a PostgreSQL connection layer using SQLAlchemy and Psycopg. Alembic manages schema migrations.

The frontend and backend run independently. There are no application tables yet. Wardrobe features, Supabase authentication and photo storage, frontend integration, and deployment are planned.

## Run Locally

Start each service from the repository root. To run both, use separate terminals. Press `Ctrl+C` in a terminal to stop its server.

### Frontend

You'll need Node.js and npm. Next.js 16.5.3 requires Node.js 20.9.0 or later. The tested setup used Node.js 24.18.0 and npm 11.16.0.

```bash
cd frontend
npm ci
npm run dev -- --hostname 127.0.0.1
```

Open [http://127.0.0.1:3000](http://127.0.0.1:3000) or the address printed by the server.

### Backend

You'll need uv and Python 3.14.11, the version pinned in [`backend/.python-version`](./backend/.python-version).

```bash
cd backend
uv sync --locked
uv run --locked uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

- [Health check](http://127.0.0.1:8000/health) returns `{"status":"ok"}` when the API is running.
- [Interactive API documentation](http://127.0.0.1:8000/docs) lets you try the endpoint in your browser.

### Database Setup

The API starts and serves `/health` without database credentials. To connect to PostgreSQL on Supabase, work in `backend/` and copy [`.env.example`](./backend/.env.example) only if you don't already have a `.env` file.

```bash
cp -n .env.example .env
```

Set `DATABASE_URL` in `.env` using the session pooler on port 5432. Keep the `postgresql+psycopg` prefix and percent-encode the password. An exported `DATABASE_URL` takes precedence. Never commit `.env`.

The template uses `sslmode=require` for encryption. Prefer `sslmode=verify-full` with a trusted CA certificate to verify the server's identity as well.

Run a read-only connection check (`SELECT 1`) and inspect the current migration revision.

```bash
uv run --locked python -m app.check_db
uv run --locked alembic current
```

There are no revisions yet. For future schema changes, import the model modules in `alembic/env.py`, generate a revision with `uv run --locked alembic revision --autogenerate -m "describe the change"`, and review the generated SQL operations before applying them with `uv run --locked alembic upgrade head`. Only migrate application-owned tables.

### Backend Tests

Run the offline tests from `backend/` with warnings treated as errors. They require no running server, database credentials, or hosted database.

```bash
uv run --locked python -m pytest -W error
```

---

Built with a love for fashion, technology, and the belief that a full closet should never mean having nothing to wear.
