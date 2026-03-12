# Travel Track Map

An interactive **travel tracking web application** that allows users to search cities, add markers on a world map, and store personal travel notes.

The application combines a **Python backend API**, **PostgreSQL database**, and an interactive **Leaflet map frontend**.

---

## Features

- Interactive world map
- Search for cities and locations
- Add travel markers
- Attach notes to each location
- Persistent storage using PostgreSQL
- Redis caching for faster API responses
- REST API built with FastAPI
- Simple and lightweight frontend

---

## Tech Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Redis

### Frontend
- JavaScript
- Leaflet.js
- OpenStreetMap

### Infrastructure (planned)
- Google Cloud Platform
- CDN (Cloudflare or similar)

---

## Architecture

```
Browser
│
Leaflet Map (Frontend)
│
FastAPI REST API
│
Redis Cache
│
PostgreSQL Database
```

---

## Project Structure

```
travel-map
│
├── backend
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── redis_cache.py
│
├── frontend
│   ├── index.html
│   └── app.js
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation

### 1 Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/travel-track-map.git
cd travel-track-map
```

---

### 2 Create a Python virtual environment

```bash
python -m venv venv
```

Activate environment

Mac / Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

---

### 3 Install dependencies

```bash
pip install -r requirements.txt
```

---

## Database Setup

Install PostgreSQL and create the database.

Enter PostgreSQL:

```bash
psql -U postgres
```

Create database:

```sql
CREATE DATABASE travelmap;
```

Create table:

```sql
CREATE TABLE places (
    id SERIAL PRIMARY KEY,
    lat DOUBLE PRECISION,
    lng DOUBLE PRECISION,
    city TEXT,
    note TEXT
);
```

---

## Redis Setup

Install Redis

Ubuntu example

```bash
sudo apt install redis
```

Start service

```bash
sudo service redis start
```

---

## Run Backend

Navigate to backend folder

```bash
cd backend
```

Run FastAPI server

```bash
uvicorn main:app --reload
```

API documentation

```
http://127.0.0.1:8000/docs
```

---

## Run Frontend

Open

```
frontend/index.html
```

in your browser.

You should see the interactive world map.

---

## API Endpoints

### Get all places

```
GET /places
```

Returns all saved travel markers.

---

### Create a new place

```
POST /places
```

Example request body

```json
{
  "lat": 48.85,
  "lng": 2.35,
  "city": "Paris",
  "note": "Amazing trip"
}
```

---

## Future Improvements

Planned features

- Timeline travel visualization
- Travel route reconstruction
- Travel heatmap
- AI-generated travel stories
- User authentication
- Photo upload
- PostGIS geospatial queries
- CDN acceleration
- Deployment on GCP

---

## Deployment (Planned)

Target infrastructure

- Google Cloud VM
- FastAPI backend
- PostgreSQL database
- Redis cache
- CDN for static assets

---

## License

MIT License