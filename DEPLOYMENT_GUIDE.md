# AgriNex 360 — Public Cloud Deployment Guide (Render + GitHub)

This guide explains **step-by-step**, in beginner-friendly language, how to publish **AgriNex 360** to the internet using **GitHub** and **Render (`https://render.com/`)** so anyone can access it via a public `https://` URL without running your laptop.

---

## Architecture After Deployment

```text
USER BROWSER (Anywhere)
   │
   ▼
PUBLIC HTTPS FRONTEND (Render Static Site: https://agrinex360-frontend.onrender.com)
   │  uses VITE_API_BASE_URL
   ▼
PUBLIC HTTPS BACKEND (Render Web Service: https://agrinex360-backend.onrender.com)
   │  FastAPI + Uvicorn + Scikit-learn + OSRM/Open-Meteo
   ▼
PERSISTENT DATABASE (Render Persistent Disk SQLite OR Render PostgreSQL)
```

---

## Step 1: Push Your Code to GitHub

> **Check first:** Right now, your local folder is not yet initialized as a Git repository. Follow these commands inside the `AgriNex360` folder in VS Code Terminal.

1. Create a new repository on [GitHub](https://github.com/new) (for example: `agrinex360`). Do **not** check "Add a README" if it is easier to push an existing folder.
2. In VS Code, open a terminal inside `AgriNex360` and run:

```powershell
cd AgriNex360
git init
git add .
git status
```

Verify that `.env`, `venv/`, `node_modules/`, `dist/`, and `agrinex360.db` are **NOT** listed in `git status` (`.gitignore` already excludes them).

3. Commit and push to GitHub (replace `YOUR-USERNAME` and `agrinex360` with your real GitHub repository URL):

```powershell
git commit -m "Prepare AgriNex 360 for Render public deployment"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/agrinex360.git
git push -u origin main
```

---

## Step 2: Create a Render Account & Connect GitHub

1. Go to [https://render.com/](https://render.com/) and click **Get Started for Free**.
2. Sign up using **Continue with GitHub** (recommended, because it connects your repositories automatically).
3. Authorize Render to access your GitHub account or select your `agrinex360` repository.

---

## Step 3: Deploy Using One-Click Blueprint (`render.yaml`) — Easiest Method

Your project already includes [render.yaml](./render.yaml) configured for both services.

1. In the Render Dashboard, click **New +** → **Blueprint**.
2. Select your `agrinex360` GitHub repository and click **Connect**.
3. Render will detect `render.yaml` with two services:
   - `agrinex360-backend` (Python Web Service)
   - `agrinex360-frontend` (Static Site)
4. Fill in the prompted environment variables (you can update `CORS_ORIGINS`, `FRONTEND_URL`, and `VITE_API_BASE_URL` right after Render creates the two URLs):
   - `ADMIN_EMAIL`: Your chosen administrator email (e.g., `admin@yourdomain.com`)
   - `ADMIN_PASSWORD`: A strong unique password for `/admin`
5. Click **Apply**.

> **Prefer setting up each service manually instead of Blueprint?** Follow **Step 4** and **Step 5** below.

---

## Step 4: Deploy the Backend Manually (Render Web Service)

1. In Render Dashboard, click **New +** → **Web Service**.
2. Connect your `agrinex360` GitHub repository.
3. Enter these exact settings:
   - **Name**: `agrinex360-backend`
   - **Region**: Choose closest to your users (e.g., `Singapore` for India)
   - **Branch**: `main`
   - **Root Directory**: `backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Under **Advanced** → **Health Check Path**, enter: `/api/health`
5. Under **Environment Variables**, add:

| Key | Value |
| --- | --- |
| `PYTHON_VERSION` | `3.11.9` |
| `ENVIRONMENT` | `production` |
| `SECRET_KEY` | Click **Generate** (or enter a long random 32+ char string) |
| `ADMIN_EMAIL` | Your chosen admin email |
| `ADMIN_PASSWORD` | Your chosen strong admin password |
| `CORS_ORIGINS` | `https://YOUR-FRONTEND-URL.onrender.com` *(add exact URL after Step 5)* |
| `FRONTEND_URL` | `https://YOUR-FRONTEND-URL.onrender.com` *(add exact URL after Step 5)* |

6. Click **Create Web Service**.
7. Wait for the build to finish. Copy your public Backend URL (for example: `https://agrinex360-backend.onrender.com`).
8. Test it in your browser:
   - `https://YOUR-BACKEND-URL.onrender.com/api/health` → should return `{"status":"ok",...,"database_connected":true}`
   - `https://YOUR-BACKEND-URL.onrender.com/docs` → opens FastAPI Swagger API docs.

---

## Step 5: Deploy the Frontend Manually (Render Static Site)

1. In Render Dashboard, click **New +** → **Static Site**.
2. Connect the same `agrinex360` GitHub repository.
3. Enter these exact settings:
   - **Name**: `agrinex360-frontend`
   - **Branch**: `main`
   - **Root Directory**: `frontend`
   - **Build Command**: `npm install && npm run build`
   - **Publish Directory**: `dist`
4. Under **Environment Variables**, add:

| Key | Value |
| --- | --- |
| `VITE_API_BASE_URL` | `https://YOUR-BACKEND-URL.onrender.com` *(no trailing slash!)* |

5. Click **Create Static Site**.
6. After creation, go to **Redirects/Rewrites** in your Static Site settings and verify this rule exists (also included in `render.yaml` and `frontend/public/_redirects`):
   - **Source**: `/*`
   - **Destination**: `/index.html`
   - **Action**: `Rewrite`
7. Copy your public Frontend URL (for example: `https://agrinex360-frontend.onrender.com`).

---

## Step 6: Connect Frontend & Backend Together

1. Open your **Backend Service** (`agrinex360-backend`) in Render → **Environment**.
2. Set both:
   - `CORS_ORIGINS` = `https://YOUR-FRONTEND-URL.onrender.com`
   - `FRONTEND_URL` = `https://YOUR-FRONTEND-URL.onrender.com`
   *(No trailing slash `/` at the end! If you also test locally, separate with a comma: `https://YOUR-FRONTEND-URL.onrender.com,http://localhost:5173`)*
3. Click **Save Changes** (Render automatically restarts the backend).
4. If you ever change `VITE_API_BASE_URL` on the Frontend Static Site, click **Manual Deploy** → **Clear build cache & deploy** on the Frontend so Vite embeds the updated backend URL into the JavaScript bundle.

---

## Step 7: Database Persistence (Important!)

On Render's **Free** Web Service tier, local disk files reset whenever the server restarts or redeploys. Choose one of these two persistence options:

### Option A — SQLite on a Render Persistent Disk (Paid Starter Web Service)
1. Open `agrinex360-backend` → **Disks** → **Add Disk**.
2. Set **Mount Path**: `/var/data` and size `1 GB`.
3. In **Environment Variables**, set:
   - `SQLITE_DB_PATH` = `/var/data/agrinex360.db`
4. Save and redeploy. Your SQLite database will now survive every restart and deployment!

### Option B — Free Managed PostgreSQL on Render (Zero-Code Migration)
Your backend already supports PostgreSQL (`psycopg2-binary` is in `requirements.txt` and `config.py` automatically normalizes `postgres://` URLs).
1. In Render Dashboard, click **New +** → **PostgreSQL** (Free plan works for testing; expires after 30 days on free tier unless upgraded).
2. Copy the **Internal Database URL** from your PostgreSQL page.
3. In `agrinex360-backend` → **Environment Variables**:
   - Set `DATABASE_URL` = `<paste Internal Database URL>`
   - Remove `SQLITE_DB_PATH` if set.
4. Save changes. On startup, SQLAlchemy automatically creates all 14 tables and seeds the initial crops, markets, historical prices, storage, fuel, repair, and safety records!

---

## Step 8: Updating Your Public Website Later

Whenever you improve code on your laptop:

```powershell
cd AgriNex360
git add .
git commit -m "Describe your update"
git push
```

Render watches your `main` branch and **automatically rebuilds and deploys** your changes.

---

## Step 9: Troubleshooting Common Deployment Errors

| Symptom | Cause | Fix |
| --- | --- | --- |
| Frontend says **"Unable to connect to the FastAPI backend"** | `VITE_API_BASE_URL` missing or wrong, or Render Free backend is waking up | Wait 30–50 seconds for Render Free cold-start and refresh. Confirm `VITE_API_BASE_URL` has `https://` and **no trailing `/`**, then trigger a **Manual Deploy** on Frontend. |
| Browser console shows **CORS policy blocked** | Backend `CORS_ORIGINS` doesn't match the exact Frontend URL | Set `CORS_ORIGINS` and `FRONTEND_URL` on Backend to your exact `https://...onrender.com` URL (no trailing `/`). |
| Refreshing `/dashboard` or `/route-planner` gives **404 Not Found** | Missing SPA rewrite rule | Add Redirect/Rewrite `/*` → `/index.html` (`Rewrite`) in Render Static Site settings (already in `render.yaml` and `frontend/public/_redirects`). |
| Admin login fails on first production deploy | `ADMIN_EMAIL` / `ADMIN_PASSWORD` not set before first boot | Set `ADMIN_EMAIL` and `ADMIN_PASSWORD` in Backend Environment Variables (for existing empty `users` table, restart backend so `seed.py` creates the admin account). |
| Data resets after backend redeploy | Using ephemeral disk SQLite on Render Free tier | Attach a Render Persistent Disk (`SQLITE_DB_PATH=/var/data/agrinex360.db`) or set `DATABASE_URL` to a Render PostgreSQL database. |
