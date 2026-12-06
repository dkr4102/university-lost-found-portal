# University Lost & Found Department — DBMS Academic Project

A full-stack academic Database Management Systems (DBMS) web application built with **Python Flask** and **SQLite 3**, implementing **ANSI/SPARC Three-Level Architecture**, **Three-Layer Code Separation**, and strict **Role-Based Access Control (RBAC)** with a **White Transparent Glassmorphism UI**.

---

## Tech Stack

- **Frontend:** HTML5, CSS3 (Transparent White Glassmorphism + muted looping video background on auth pages), Vanilla JavaScript, Chart.js
- **Backend:** Python 3, Flask (`werkzeug.security` password hashing, session authentication, REST & HTML controllers)
- **Database:** SQLite 3 (`database/lost_and_found.db`) with `PRAGMA foreign_keys = ON` and Write-Ahead Logging (`WAL` mode)

---

## Project Architecture & Structure

Strict separation across presentation, business logic, data access, and physical storage:

```text
Lost and Found/
├── frontend/
│   ├── templates/            # Jinja2 HTML views (landing, login, register, dashboard, browse, report, my_reports, notifications, admin)
│   ├── static/               # CSS (style.css), JS (chart.min.js), auth video (video/bg.mp4)
│   └── static_preview/       # Standalone static HTML snapshots
├── backend/
│   ├── app/
│   │   ├── routes/           # HTTP & JSON endpoints (Zero SQL)
│   │   ├── services/         # Business logic, role authorization & notification workflows
│   │   ├── repositories/     # Parameterized SQLite queries (INSERT, SELECT, UPDATE, DELETE, JOIN)
│   │   ├── models/           # Entity dataclasses
│   │   └── utils/            # SQLite connection manager, schema bootstrap & metadata introspection
│   ├── tests/                # Security, auth & workflow test suites
│   ├── config.py             # Centralized paths & Flask settings
│   ├── main.py               # Backend application factory & runner
│   └── wsgi.py               # WSGI entry point
├── database/
│   ├── lost_and_found.db     # Physical SQLite database file
│   ├── schema.sql            # DDL: Tables, PK/FK constraints, CHECK constraints & indexes
│   ├── seed.sql              # Initial demo accounts, items & notifications
│   └── queries.sql           # Reference SQL queries
├── documents/                # ER Diagram, 3-Level Architecture docs, SQL reference, Report & Screenshots
├── main.py                   # Root application launcher
├── requirements.txt          # Python dependencies
├── Procfile                  # Production start command (gunicorn main:app)
└── render.yaml               # Render cloud deployment blueprint
```

---

## Database Schema (`database/schema.sql`)

| Table | Primary Key | Key Columns & Constraints | Foreign Keys |
| :--- | :--- | :--- | :--- |
| **`users`** | `user_id` | `name`, `email` (`UNIQUE`), `password_hash`, `role` (`student`, `faculty`, `admin`), `created_at` | — |
| **`lost_items`** | `lost_item_id` | `item_name`, `category`, `description`, `lost_location`, `lost_date`, `status` (`SEARCHING`, `FOUND`, `COLLECTED`) | `user_id` → `users(user_id)` (`ON DELETE CASCADE`) |
| **`found_items`** | `found_item_id` | `item_name`, `description`, `found_location`, `found_date`, `status` (`AVAILABLE`, `CLAIMED`, `DISPOSED`) | `user_id` → `users(user_id)` (`ON DELETE SET NULL`) |
| **`notifications`** | `notification_id` | `message`, `is_read` (`0` or `1`), `created_at` | `user_id` → `users(user_id)` (`ON DELETE CASCADE`) |

**Secondary Indexes:** `idx_users_email`, `idx_lost_items_user`, `idx_lost_items_status`, `idx_found_items_user`, `idx_notifications_user`.

---

## Role-Based Features & Security

| Capability | Student & Faculty | Admin |
| :--- | :--- | :--- |
| **Item Reporting (`/report`)** | Submit personal lost-item reports (`Report Lost Item`, auto-bound to session `user_id`) | Strictly **Register Found Item** only (`Report Lost Item` removed for Admin) |
| **My Reports & Notifications** | Strictly isolated to own account (`WHERE user_id = ?`) | No personal `My Reports`; views & resolves all campus reports in **Admin Console** (`/admin`) |
| **Browse Items (`/browse`)** | Sees/manages only items reported under own account | Sees & manages all campus found items |
| **Dashboard (`/dashboard`)** | Personal KPIs, analytics charts, own lost reports & notifications | Campus-wide KPIs, users directory, found inventory & **Physical DBMS Architecture** (SQLite WAL stats & live table DDL) |
| **Security Enforcement** | Blocks URL/API parameter tampering (`?user_id=`) and unauthorized found-item submissions/deletions with `401` / `403` | Full authenticated administrative control (`/admin/login`, `/admin/mark-found/<id>`) |

---

## Quick Start

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Run the Application
```powershell
python main.py
```
Open **`http://127.0.0.1:5000`** in your browser.

### 3. Demo Accounts (Seeded in `database/seed.sql`)
| Role | Email | Password |
| :--- | :--- | :--- |
| **Student** | `rahul@university.edu` | `student@123` |
| **Faculty** | `rjenkins@university.edu` | `student@123` |
| **Admin** | `admin@university.edu` | `admin@123` |

---

## Automated Verification Tests

Run the full integration and role-isolation test suite from the project root:

```powershell
python backend/tests/test_user_isolation_security.py
python backend/tests/test_auth_flow.py
python backend/tests/test_demo_flow.py
```

---

## Database Inspection & Cloud Deployment

- **DB Browser for SQLite:** Open `database/lost_and_found.db` to inspect live tables, constraints, and execute reference queries from `database/queries.sql`.
- **Cloud Deployment (Render / Railway):** Configured via `render.yaml` and `Procfile` (`gunicorn main:app` with `pip install -r requirements.txt`).
