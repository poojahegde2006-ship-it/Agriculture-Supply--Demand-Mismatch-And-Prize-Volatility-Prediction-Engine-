# AgriNex 360 — AI-Powered Agricultural Intelligence, Smart Logistics & GPS Navigation

> **"Grow Smart. Store Safe. Sell Better."**

AgriNex 360 is a full-stack agricultural decision intelligence and logistics platform built with **React + Vite + Tailwind CSS + Three.js + Recharts + Leaflet** on the frontend and **FastAPI + SQLAlchemy + SQLite + Scikit-learn + Pandas + OSRM** on the backend.

---

## Core Modules (16 Pages)

1. **Landing Page (`/`)**: Interactive 3D Three.js farmland, cold warehouse, and moving freight truck (with automatic 2D fallback if WebGL is unavailable).
2. **Farmer Dashboard (`/dashboard`)**: Crop KPIs, ML next-day forecast, best net-profit market, weather advisories, cold storage, fuel stations, and recent transport requests.
3. **Crop Price Prediction (`/forecast`)**: Chronological Random Forest & 7-Day Moving Average forecasting, MAE & RMSE evaluation (no future leakage), uncertainty bands, sample CSV download, and custom CSV upload with automatic validation/cleaning.
4. **Smart Market Finder (`/markets`)**: Compares Hubballi, Bengaluru, Belagavi, and Davanagere using `Net Revenue = Expected Selling Revenue − Transport Cost − Storage Cost − Other Costs`.
5. **Transport Marketplace (`/transport`)**: Filterable mini-trucks, pickups, tractors, and heavy trucks with cost calculation and SQLite-persisted booking requests.
6. **Advanced GPS Route Planner (`/route-planner`)**: OSRM road routing generating **Shortest**, **Fastest**, and **Economical** routes, fuel cost calculator, interactive Leaflet map with corridor fuel/repair/rest/storage markers, and click-to-pin or browser GPS location input.
7. **Live Navigation Dashboard (`/live-navigation`)**: Turn-by-turn maneuvers, live browser Geolocation tracking (with manual position fallback), and automatic route deviation detection (`"You have moved away from your selected route."` + `RECOMMEND NEW ROUTE`).
8. **Weather & Crop Protection (`/weather`)**: Live Open-Meteo API integration with clearly labelled demonstration fallback and harvest/transit advisories.
9. **Cold Storage Finder & Spoilage Estimator (`/cold-storage`)**: Nearby cold storage capacity/charges plus crop spoilage & selling-urgency estimator (clearly labelled as an estimate).
10. **Fuel Station Finder (`/fuel-finder`)**: Diesel, Petrol, and CNG station search with distance sorting and clearly labelled sample fuel prices.
11. **Vehicle Repair Finder (`/repair-finder`)**: Heavy truck, tractor, puncture, and 24x7 breakdown repair centres.
12. **Night Safety & Farmer Facilities (`/night-safety`)**: Truck parking, rest areas, sleeping accommodation, canteens, water, restrooms, hospitals, and emergency info with explicit `sample_unverified` transparency badges.
13. **Agricultural Market Redistribution (`/redistribution`)**: Surplus-to-deficit crop transfer recommendations with an interactive What-If Simulator.
14. **Price Crash Early Warning (`/price-crash`)**: LOW / MEDIUM / HIGH risk alerts computed from historical arrivals and ML forecasts.
15. **Multilingual Farmer Assistant (`/assistant`)**: English, Kannada (`ಕನ್ನಡ`), Hindi (`हिन्दी`), Telugu (`తెలుగు`), Tamil (`தமிழ்`), and Marathi (`मराठी`) UI translation + database-backed Q&A assistant.
16. **Admin Dashboard (`/admin`)**: PBKDF2-SHA256 password-hashed authentication (`admin@agrinex360.in` / `Admin@123`) to manage crops, markets, CSVs, transport requests, storage facilities, and forecast logs.

---

## Project Structure

```text
AgriNex360/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── seed.py
│   │   ├── routers/
│   │   ├── services/
│   │   └── utils/
│   ├── data/sample_prices.csv
│   ├── tests/test_api.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   ├── services/api.js
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── .env.example
└── README.md
```

---

## Required Software (Windows & VS Code)

- **Python 3.11+** (or Python 3.10–3.12)
- **Node.js 18+** and **npm**
- **Visual Studio Code**

---

## Installation & Running (Two Terminals in VS Code)

Open the `AgriNex360` folder in Visual Studio Code, then open **two separate terminals** (`Terminal -> New Terminal`).

### Terminal 1 — Backend (FastAPI + SQLite + ML)

```powershell
cd AgriNex360\backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- On startup, FastAPI automatically creates `agrinex360.db` and seeds 6 crops, 4 APMC markets, 1,440 historical sample price rows (`data/sample_prices.csv`), transport providers, cold storages, fuel stations, repair centres, and farmer facilities (without duplicating records on restarts).
- Backend API: `http://127.0.0.1:8000`
- Interactive Swagger Docs: `http://127.0.0.1:8000/docs`

> **Note:** If `Activate.ps1` is blocked by PowerShell Execution Policy, run:
> `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`
> or run Uvicorn directly via `.\venv\Scripts\python.exe -m uvicorn app.main:app --reload`.

### Terminal 2 — Frontend (React + Vite)

```powershell
cd AgriNex360\frontend
npm install
npm run dev
```

- Open your browser at: `http://localhost:5173`

---

## Demo & Security Notes

- **Admin Account**: In local development (`ENVIRONMENT=development`), a local dev admin account is seeded automatically, or you can configure `ADMIN_EMAIL` and `ADMIN_PASSWORD` in `.env` / Render Environment Variables. In production (`ENVIRONMENT=production`), set `ADMIN_EMAIL` and `ADMIN_PASSWORD` as environment variables rather than using default passwords.
- **Public Deployment**: See [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) and `render.yaml` for step-by-step Render Cloud deployment instructions.
- **Transparency**: Sample market prices, sample transport providers, sample fuel prices, fallback weather data, and `sample_unverified` rest facilities are clearly labelled in both API responses and the UI whenever live feeds are unavailable.

---

## Running Automated Tests

### Backend Tests (`pytest`)
```powershell
cd AgriNex360\backend
.\venv\Scripts\python.exe -m pytest -v
```

### Frontend Production Build
```powershell
cd AgriNex360\frontend
npm run build
```

---

## Common Troubleshooting

- **Frontend shows "Unable to connect to the FastAPI backend"**: Confirm Terminal 1 is running `uvicorn app.main:app --reload` on port `8000`.
- **OSRM routing / Open-Meteo weather unreachable offline**: AgriNex 360 automatically switches to clearly labelled fallback road estimates and demonstration weather data instead of crashing.
- **Browser GPS permission denied**: Click directly on the Leaflet map or type your starting city/market name manually.
