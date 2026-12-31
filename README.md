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
- [`backend/`](./backend/) contains a Python API built with FastAPI and managed with uv. It includes a health endpoint, an automated test for that endpoint, and interactive API documentation.

The frontend and backend run independently. Connecting them, building the wardrobe features, and deploying the app are still planned. The project will use PostgreSQL for data and Supabase for authentication and photo storage.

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

### Backend Tests

Run the tests from `backend/` with warnings treated as errors. The tests run without a separate server.

```bash
uv run --locked python -m pytest -W error
```

---

Built with a love for fashion, technology, and the belief that a full closet should never mean having nothing to wear.
