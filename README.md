# ReSource 
### Circular Resource-Sharing Platform

ReSource is a full-stack web application that connects individuals and businesses with surplus reusable materials to people who need them. It aims to reduce material waste by making resource discovery, sharing and reuse easier.

## Features

- User registration and JWT authentication.
- Role-based access (Individual, Business, Admin).
- Create, update and manage resource listings.
- Search and filter resources by category and location.
- Request resources and manage approvals.
- Dashboard for listings and resource requests.
- Basic resource reuse statistics.

## Tech Stack

- **Frontend:** React, CSS
- **Backend:** Python, Flask, REST API
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Authentication:** JWT
- **Testing:** Pytest, Vitest, React Testing Library
- **DevOps:** Docker, Docker Compose, Jenkins
- **Version Control:** Git, GitHub

## Project Structure

```text
ReSource/
├── frontend/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
│   │   └── services/
│   ├── tests/
│   ├── app.py
│   └── config.py
├── docker-compose.yml
├── Jenkinsfile
├── .env.example
└── README.md
```

## Setup

**1. Clone the repository**
```bash
git clone <YOUR_REPOSITORY_URL>
cd ReSource
```

**2. Set up the backend**
```bash
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**3. Configure environment variables**

Create a `.env` file in `backend/`:

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/resource_db
JWT_SECRET_KEY=YOUR_SECRET_KEY
```

**4. Run the backend**
```bash
python app.py
```

API: `http://127.0.0.1:5000`

## Testing

Automated backend and frontend tests will be implemented using Pytest, Vitest and React Testing Library.

## DevOps & CI/CD

The project aims to implement:
- Docker-based application containerization.
- Docker Compose for service orchestration.
- Jenkins pipelines for automated builds and testing.
- Continuous Integration and deployment workflows.

## Development Status

Currently implemented: Flask backend initialization, PostgreSQL database setup and connectivity.

Authentication, resource APIs, frontend, automated testing, Docker and Jenkins integration are under development.

---

**ReSource — Connecting surplus resources with new possibilities.**