# Frontend &mdash; University Lost & Found Department

This directory contains all client-side presentation assets and templates.

## Structure

```
frontend/
├── templates/
│   ├── _auth_video_bg.html   # Shared muted looping video background for login & registration
│   ├── admin.html            # Department administrator dashboard
│   ├── admin_login.html      # Protected admin login view
│   ├── base.html             # Main layout, navigation & footer
│   ├── browse.html           # Role-scoped found items catalog
│   ├── dashboard.html        # Operations & DBMS analytics dashboard
│   ├── landing.html          # Public landing overview
│   ├── login.html            # User sign-in with role switcher & video background
│   ├── my_reports.html       # User's submitted lost item reports
│   ├── notifications.html    # User inbox updates
│   ├── register.html         # Account registration page with video background
│   └── report.html           # Lost item submission (and admin found item form)
├── static/
│   ├── css/
│   │   └── style.css         # White theme transparent glassmorphism stylesheet
│   ├── js/
│   │   └── chart.min.js      # Chart.js library for dashboard analytics
│   └── video/
│       └── bg.mp4            # Muted looping background video for auth pages
└── static_preview/           # Standalone static HTML snapshots
```

## Architectural Isolation Rule
- The frontend contains **zero SQL queries** and **no direct database access**.
- It communicates exclusively with the backend routes via Jinja templates and HTTP form submissions.
