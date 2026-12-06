"""
Automated Verification for User Registration, Login, Session Protection, and DB Persistence.
"""

import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.main import create_app
from backend.app.utils.db import get_db_connection


def run_auth_tests():
    app = create_app()
    client = app.test_client()

    test_email = "auth_test_student@university.edu"

    # Clean up any leftover test user from previous runs
    with get_db_connection() as conn:
        existing = conn.execute(
            "SELECT user_id FROM users WHERE LOWER(email) = LOWER(?)", (test_email,)
        ).fetchone()
        if existing:
            conn.execute("DELETE FROM users WHERE user_id = ?", (existing["user_id"],))

    print("=================================================================")
    print(" STARTING USER REGISTRATION & LOGIN VERIFICATION")
    print("=================================================================")

    # 1. Landing page renders without exposing private user records OR nav links
    res_home = client.get("/")
    assert res_home.status_code == 200
    assert b"Reuniting Lost Campus Belongings" in res_home.data
    assert b"rahul@university.edu" not in res_home.data
    assert b"schen@university.edu" not in res_home.data
    assert b'href="/dashboard"' not in res_home.data
    assert b'href="/browse"' not in res_home.data
    assert b'href="/report"' not in res_home.data
    assert b'href="/my-reports"' not in res_home.data
    assert b'href="/notifications"' not in res_home.data
    assert b'href="/admin"' not in res_home.data
    print("[PASS] 0. Landing page (/) hides Dashboard/Browse/Report/MyReports/Notifications/Admin before sign-in")

    # 1b. All portal routes redirect to /login when signed out
    for path in ("/dashboard", "/browse", "/report", "/my-reports", "/notifications"):
        res = client.get(path)
        assert res.status_code == 302, f"Expected 302 on {path}, got {res.status_code}"
        assert "/login" in res.location
    print("[PASS] 1. All portal routes (/dashboard, /browse, /report, /my-reports, /notifications) redirect to /login when signed out")

    # 2. Validation checks on /register
    res = client.post("/register", data={
        "name": "Auth Test User",
        "email": test_email,
        "role": "admin",  # should be rejected
        "password": "password123",
        "confirm_password": "password123"
    }, follow_redirects=True)
    assert b"Role must be either Student or Faculty" in res.data

    res = client.post("/register", data={
        "name": "Auth Test User",
        "email": test_email,
        "role": "student",
        "password": "password123",
        "confirm_password": "different123"
    }, follow_redirects=True)
    assert b"Passwords do not match" in res.data
    print("[PASS] 2. Registration validation rejects disallowed roles and mismatched passwords")

    # 3. Successful registration persists user + hashed password + welcome notification
    res = client.post("/register", data={
        "name": "Auth Test User",
        "email": test_email,
        "role": "student",
        "password": "MySecretPassword1!",
        "confirm_password": "MySecretPassword1!"
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Account created successfully" in res.data
    assert b"Auth Test User" in res.data

    with get_db_connection() as conn:
        user_row = conn.execute(
            "SELECT * FROM users WHERE LOWER(email) = LOWER(?)", (test_email,)
        ).fetchone()
        assert user_row is not None
        assert user_row["password_hash"] != "MySecretPassword1!"
        assert len(user_row["password_hash"]) > 20
        test_user_id = user_row["user_id"]

        notif = conn.execute(
            "SELECT * FROM notifications WHERE user_id = ?", (test_user_id,)
        ).fetchone()
        assert notif is not None
    print(f"[PASS] 3. New user #{test_user_id} registered in SQLite with hashed password & welcome notification")

    # 4. Logout clears session
    res = client.get("/logout", follow_redirects=True)
    assert res.status_code == 200
    assert b"You have been signed out" in res.data
    res_check = client.get("/my-reports")
    assert res_check.status_code == 302 and "/login" in res_check.location
    print("[PASS] 4. Logout cleared session and re-enabled route protection")

    # 5. Duplicate registration rejected
    res = client.post("/register", data={
        "name": "Duplicate User",
        "email": test_email,
        "role": "faculty",
        "password": "AnotherPassword1!",
        "confirm_password": "AnotherPassword1!"
    }, follow_redirects=True)
    assert b"already registered" in res.data
    print("[PASS] 5. Duplicate email registration prevented")

    # 6. Invalid login rejected
    res = client.post("/login", data={
        "email": test_email,
        "password": "WrongPassword"
    }, follow_redirects=True)
    assert b"Invalid email or password" in res.data
    print("[PASS] 6. Invalid password login rejected")

    # 7. Valid login + authenticated lost item report under new user's ID
    res = client.post("/login", data={
        "email": test_email,
        "password": "MySecretPassword1!"
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Welcome back, Auth Test User!" in res.data

    res = client.post("/report", data={
        "item_name": "Auth Flow Test Umbrella",
        "category": "Personal Belongings",
        "description": "Black compact umbrella",
        "lost_location": "Main Gate",
        "lost_date": "25-11-2026"
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Auth Flow Test Umbrella" in res.data

    with get_db_connection() as conn:
        item = conn.execute(
            "SELECT * FROM lost_items WHERE user_id = ? AND item_name = 'Auth Flow Test Umbrella'",
            (test_user_id,)
        ).fetchone()
        assert item is not None
    print("[PASS] 7. Authenticated user logged in and submitted lost report under their own DB user_id")

    # 7b. Verify strict per-user data isolation & authenticated nav links on /dashboard
    res_user_dash = client.get("/dashboard")
    assert res_user_dash.status_code == 200
    assert b'href="/dashboard"' in res_user_dash.data
    assert b'href="/browse"' in res_user_dash.data
    assert b'href="/report"' in res_user_dash.data
    assert b'href="/my-reports"' in res_user_dash.data
    assert b'href="/notifications"' in res_user_dash.data
    assert b'href="/admin"' not in res_user_dash.data
    assert b"Auth Flow Test Umbrella" in res_user_dash.data
    assert test_email.encode() in res_user_dash.data
    assert b"rahul@university.edu" not in res_user_dash.data
    assert b"schen@university.edu" not in res_user_dash.data
    assert b"HP Laptop Charger 65W USB-C" not in res_user_dash.data
    assert b"MacBook Air M2 13-inch" not in res_user_dash.data
    print("[PASS] 7b. Logged-in user sees ONLY their own data on /dashboard (other users' data hidden)")

    # 8. Seeded student & admin login check + Admin sees ALL database users
    client.get("/logout")
    res = client.post("/login", data={
        "email": "rahul@university.edu",
        "password": "student@123"
    }, follow_redirects=True)
    assert b"Welcome back, Rahul Verma!" in res.data
    res_rahul_dash = client.get("/dashboard")
    assert b"HP Laptop Charger 65W USB-C" in res_rahul_dash.data
    assert b"Auth Flow Test Umbrella" not in res_rahul_dash.data
    assert test_email.encode() not in res_rahul_dash.data
    client.get("/logout")

    res = client.post("/login", data={
        "email": "admin@university.edu",
        "password": "admin@123"
    }, follow_redirects=True)
    assert b"Department Admin Dashboard" in res.data
    assert test_email.encode() in res.data
    assert b"rahul@university.edu" in res.data
    res_admin_dash = client.get("/dashboard")
    assert test_email.encode() in res_admin_dash.data
    assert b"Auth Flow Test Umbrella" in res_admin_dash.data
    assert b"HP Laptop Charger 65W USB-C" in res_admin_dash.data
    print("[PASS] 8. Seeded student sees own data; Admin sees ALL users & database records")

    # 9. Clean up test user (cascades to lost_items and notifications)
    with get_db_connection() as conn:
        conn.execute("DELETE FROM users WHERE user_id = ?", (test_user_id,))
    print("[PASS] 9. Test records cleaned up")

    print("\n=================================================================")
    print(" ALL REGISTRATION & LOGIN TESTS PASSED SUCCESSFULLY!")
    print("=================================================================")


if __name__ == "__main__":
    run_auth_tests()
