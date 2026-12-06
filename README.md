# University Lost & Found Department — DBMS Academic Project

A full-stack academic Database Management Systems (DBMS) web application built with **Python Flask** and **SQLite 3**, implementing **ANSI/SPARC Three-Level Architecture**, **Three-Layer Code Separation**, strict **Role-Based Access Control (RBAC)**, and a **White Transparent Glassmorphism UI**.

> **Live Interactive Portal (GitHub Pages):** https://dkr4102.github.io/university-lost-found-portal/  
> **Source Repository:** https://github.com/dkr4102/university-lost-found-portal

---

## Table of Contents

- [Tech Stack](#tech-stack)
- [Key Features & Security](#key-features--security)
- [Application Output & UI Screenshots](#application-output--ui-screenshots)
- [System Architecture & Project Structure](#system-architecture--project-structure)
- [Database Schema (`database/schema.sql`)](#database-schema-databaseschemasql)
- [Quick Start (Local Setup)](#quick-start-local-setup)
- [Demo Accounts & Credentials](#demo-accounts--credentials)
- [Automated Verification Tests](#automated-verification-tests)
- [Cloud & Static Deployment](#cloud--static-deployment)
- [Academic Documentation](#academic-documentation)

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend (Presentation)** | HTML5, Jinja2 Templates, CSS3 (White Transparent Glassmorphism + looping video background on auth pages), Vanilla ES6+ JavaScript, Chart.js |
| **Backend (Application & API)** | Python 3.12, Flask 3 (`werkzeug.security` scrypt password hashing, signed session cookies, HTML & JSON REST controllers) |
| **Database (Storage)** | SQLite 3 (`database/lost_and_found.db`) with `PRAGMA foreign_keys = ON`, `PRAGMA journal_mode = WAL`, and secondary indexes |
| **Deployment & Testing** | Gunicorn (`Procfile`, `render.yaml`), GitHub Pages (`gh-pages`), Python integration & isolation test suites |

---

## Key Features & Security

- **Authentication & Salted Password Hashing:** Student and Faculty self-registration (`/register`) and role-based sign-in (`/login`) with `werkzeug.security` password hashes stored in SQLite.
- **Strict Role-Based Access Control (RBAC) & User Isolation:**
  - **Students & Faculty** can only view, track, and manage their own lost reports (`/my-reports`), personal found-item logs (`/browse`), personal dashboard metrics (`/dashboard`), and private alerts (`/notifications`).
  - **Administrators** access campus-wide KPIs, user directories, recovered found-item inventory, lost-report resolution (`Mark as Found` with automated student notification dispatch), and live SQLite Physical DBMS Architecture introspection.
- **Anti-Tampering Enforcement:** Blocks cross-user query/API parameter spoofing (`?user_id=`), unauthorized found-item submissions, and unauthorized deletions with `401 Unauthorized` / `403 Forbidden`.
- **Interactive Analytics:** Switchable **Doughnut**, **Polar Area**, and **Bar** Chart.js visualizations for category breakdowns alongside horizontal **Campus Activity Hotspots** and live table filtering.

---

## Application Output & UI Screenshots

### 1. Public Landing, Sign In & Registration

**Public Landing Page (`/`)** — Live recovery metrics, 3-step portal workflow, and role-based entry cards:

![Public Landing Page](Images/Screenshot%202026-12-03%20224249.png)

| Portal Sign In (`/login`) — Video Background & 1-Click Demo Switch | Account Registration (`/register`) — Student & Faculty Signup |
| :---: | :---: |
| ![Portal Sign In](Images/Screenshot%202026-12-03%20224333.png) | ![Create University Account](Images/Screenshot%202026-12-03%20224353.png) |

---

### 2. Student & Faculty Workflows (Role-Scoped & Isolated)

**Student Personal Master Dashboard (`/dashboard`)** — Personal report KPIs, recovery rate meter, category distribution chart, and campus hotspot analytics:

![Student Personal Master Dashboard](Images/Screenshot%202026-12-03%20224424.png)

| Browse Found Items (`/browse`) — User-Scoped Inventory | Report Lost Belonging (`/report`) — Intake Form |
| :---: | :---: |
| ![Browse Found Items](Images/Screenshot%202026-12-03%20224440.png) | ![Report Lost Belonging](Images/Screenshot%202026-12-03%20224525.png) |

| My Lost Item Reports (`/my-reports`) — Status Tracking | Notifications Inbox (`/notifications`) — Recovery Alerts |
| :---: | :---: |
| ![My Lost Item Reports](Images/Screenshot%202026-12-03%20224534.png) | ![Notifications Inbox](Images/Screenshot%202026-12-03%20224547.png) |

---

### 3. Department Administrator Dashboard & Console

**Master Operations & DBMS Analytics Dashboard (`/dashboard` as Admin)** — Campus-wide lost & found KPIs, unlocked user counts, and category/location analytics:

![Admin Master Dashboard](Images/Screenshot%202026-12-03%20224646.png)

**Department Admin Console (`/admin`)** — Inspect all campus lost item reports, view reporter identities, and trigger one-click **Mark as Found** recovery notifications:

![Department Admin Console](Images/Screenshot%202026-12-03%20224913.png)

---

## System Architecture & Project Structure

The codebase enforces **Three-Layer Separation** (zero SQL in templates or HTTP routes) aligned with the **ANSI/SPARC Three-Level DBMS Architecture**:

```text
Browser Client (HTML5 / Glassmorphism CSS / Chart.js)
        │  HTTP (GET / POST / JSON REST)
        ▼
Routes & Controllers   (backend/app/routes/lost_found_routes.py)   [Zero SQL]
        │  Python Service Calls & RBAC Guards
        ▼
Service Layer          (backend/app/services/lost_found_service.py) [Business Logic]
        │  Data Access Calls
        ▼
Repository Layer       (backend/app/repositories/lost_found_repo.py) [Parameterized SQL]
        │  SQLite WAL Connection Manager (backend/app/utils/db.py)
        ▼
SQLite 3 Database      (database/lost_and_found.db)
```

```text
Lost and Found/
├── frontend/
│   ├── templates/            # Jinja2 HTML views (landing, login, register, dashboard, browse, report, my_reports, notifications, admin, admin_login)
│   ├── static/               # CSS (css/style.css), Chart.js (js/chart.min.js), auth video (video/bg.mp4)
│   └── static_preview/       # Standalone static HTML snapshots
├── backend/
│   ├── app/
│   │   ├── routes/           # HTTP & REST JSON endpoints (Zero SQL)
│   │   ├── services/         # Business logic, password hashing, RBAC & notification workflows
│   │   ├── repositories/     # Parameterized SQLite queries (INSERT, SELECT, UPDATE, DELETE, JOIN)
│   │   ├── models/           # Entity dataclasses
│   │   └── utils/            # SQLite WAL connection manager, schema bootstrap & metadata introspection
│   ├── tests/                # Security, auth & workflow verification suites
│   ├── config.py             # Centralized paths & Flask settings
│   ├── main.py               # Backend application factory & runner
│   └── wsgi.py               # WSGI entry point
├── database/
│   ├── lost_and_found.db     # Physical SQLite 3 database file
│   ├── schema.sql            # DDL: Tables, PK/FK constraints, CHECK constraints & indexes
│   ├── seed.sql              # Initial demo users, items & notifications
│   └── queries.sql           # Reference SQL queries
├── documents/                # Academic Report (MD & HTML), Architecture docs, ER Diagram, SQL reference & Screenshots
├── Images/                   # Full-resolution application output screenshots
├── main.py                   # Root application & WSGI launcher
├── requirements.txt          # Python dependencies (Flask, gunicorn)
├── Procfile                  # Production start command (gunicorn main:app)
└── render.yaml               # Render cloud deployment blueprint
```

---

## Database Schema (`database/schema.sql`)

| Table | Primary Key | Key Columns & Constraints | Foreign Keys |
| :--- | :--- | :--- | :--- |
| **`users`** | `user_id` | `name`, `email` (`UNIQUE`), `password_hash`, `role` (`student`, `faculty`, `admin`), `created_at` | — |
| **`lost_items`** | `lost_item_id` | `item_name`, `category`, `description`, `lost_location`, `lost_date`, `status` (`SEARCHING`, `FOUND`, `COLLECTED`), `created_at` | `user_id` → `users(user_id)` (`ON DELETE CASCADE`) |
| **`found_items`** | `found_item_id` | `item_name`, `description`, `found_location`, `found_date`, `status` (`AVAILABLE`, `CLAIMED`, `DISPOSED`), `created_at` | `user_id` → `users(user_id)` (`ON DELETE SET NULL`) |
| **`notifications`** | `notification_id` | `message`, `is_read` (`0` or `1`), `created_at` | `user_id` → `users(user_id)` (`ON DELETE CASCADE`) |

**Secondary Indexes:** `idx_users_email`, `idx_lost_items_user`, `idx_lost_items_status`, `idx_found_items_user`, `idx_notifications_user`.

---

## Quick Start (Local Setup)

### 1. Clone the Repository
```powershell
git clone https://github.com/dkr4102/university-lost-found-portal.git
cd university-lost-found-portal
```

### 2. Install Dependencies
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Run the Application
```powershell
python main.py
```
Open **`http://127.0.0.1:5000`** in your browser.

---

## Demo Accounts & Credentials

Seeded in `database/seed.sql`:

| Role | Name | Email | Password | Portal Scope |
| :--- | :--- | :--- | :--- | :--- |
| **Student** | Rahul Verma | `rahul@university.edu` | `student@123` | Report lost items, view own reports, browse own found logs, receive alerts |
| **Faculty** | Prof. Robert Jenkins | `rjenkins@university.edu` | `student@123` | Faculty portal access, personal lost reports & alerts |
| **Admin** | Lost & Found Department | `admin@university.edu` | `admin@123` | Campus-wide reports & inventory, register found items, mark items found, DBMS specs |

---

## Automated Verification Tests

Run all integration, authentication, and user-isolation security suites from the project root:

```powershell
python backend/tests/test_user_isolation_security.py
python backend/tests/test_auth_flow.py
python backend/tests/test_demo_flow.py
```

---

## Cloud & Static Deployment

- **GitHub Pages (Interactive Static Demo):** Deployed via the `gh-pages` branch at **https://dkr4102.github.io/university-lost-found-portal/** using client-side `localStorage` seeded with demo data (since GitHub Pages serves static HTML/CSS/JS only).
- **Render / Railway (Full Python Flask + SQLite Server):** Pre-configured with `render.yaml` and `Procfile` (`gunicorn main:app` with `pip install -r requirements.txt`). Connect `https://github.com/dkr4102/university-lost-found-portal` on Render or Railway to deploy the live Flask backend.
- **DB Browser for SQLite:** Open `database/lost_and_found.db` to inspect tables, schema constraints, WAL status, and run queries from `database/queries.sql`.

---

## Academic Documentation

- [Project Report (Markdown)](documents/PROJECT_REPORT.md) · [Printable Report (HTML)](documents/PROJECT_REPORT.html)
- [ANSI/SPARC Three-Level Architecture](documents/Architecture/three_level_architecture.md) · [Data Independence](documents/Architecture/data_independence.md)
- [Entity-Relationship Diagram](documents/ER_Diagram/er_diagram.md)
- [SQL Reference Guide](documents/SQL/sql_reference.md)
