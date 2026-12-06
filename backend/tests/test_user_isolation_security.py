"""
Comprehensive Verification Suite:
1. Role-Based Browse Items Visibility:
   - Normal User / Student: sees ONLY found items reported by their own account
   - Faculty: sees ONLY found items reported by their own account
   - Admin: sees ALL found items reported across campus by all users
2. Multi-User Isolation on My Reports, Dashboard & Notifications
3. URL Manipulation & Direct API Security Enforcement (403 Forbidden on Unauthorized Access)
4. Unauthorized Found Item Deletion Prevention (403 Forbidden on Other User's Items)
5. Spoofed user_id Prevention on Report Submission
6. Role-Based Permissions (Student, Faculty, Admin)
"""

import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.main import create_app
from backend.app.utils.db import get_db_connection, initialize_database


def run_isolation_tests():
    initialize_database()
    app = create_app()
    client_a = app.test_client()
    client_b = app.test_client()

    print("=" * 75)
    print(" STARTING ROLE-BASED BROWSE ITEMS & USER ISOLATION VERIFICATION")
    print("=" * 75)

    # -------------------------------------------------------------------------
    # STEP 1: User A (Rahul Verma - Student) Login & Actions
    # -------------------------------------------------------------------------
    print("\n--- [Phase 1: User A (Student - Rahul Verma)] ---")
    res_a_login = client_a.post("/login", data={
        "email": "rahul@university.edu",
        "password": "student@123"
    }, follow_redirects=True)
    assert res_a_login.status_code == 200
    assert b"Welcome back, Rahul Verma!" in res_a_login.data
    print("[PASS] 1.1 User A (Rahul Verma) authenticated successfully.")

    # User A views Browse Items: Must see ONLY items reported by User A
    res_a_browse = client_a.get("/browse")
    assert res_a_browse.status_code == 200
    assert b"Scientific Calculator TI-84 Plus" in res_a_browse.data  # Item 1 (Rahul's)
    # Must NOT see items reported by other users/faculty
    assert b"Water Bottle Hydro Flask" not in res_a_browse.data  # Item 2 (Prof. Jenkins')
    assert b"Silver Wrist Watch Seiko" not in res_a_browse.data  # Item 3 (Sarah Chen's)
    assert b"Black Leather Wallet" not in res_a_browse.data  # Item 4 (Marcus Taylor's)
    assert b"Sony Wireless Headphones" not in res_a_browse.data  # Item 5 (Prof. Jenkins')
    assert b"Hydro Flask Travel Mug" not in res_a_browse.data  # Item 7 (Prof. Jenkins')
    print("[PASS] 1.2 User A sees ONLY their own reported found items on /browse (all others hidden).")

    # User A checks Report page: Must NOT see "I Found / Turned In an Item"
    res_a_get_report = client_a.get("/report")
    assert res_a_get_report.status_code == 200
    assert b"I Found / Turned In an Item" not in res_a_get_report.data
    assert b"Turn In / Register Found Item" not in res_a_get_report.data
    # Attempting to submit report_type='found' must be blocked with 403
    res_a_illegal_found = client_a.post("/report", data={
        "report_type": "found",
        "item_name": "Unauthorized Student Found Item",
        "found_location": "Dorm Hall",
        "found_date": "28-11-2026"
    })
    assert res_a_illegal_found.status_code == 403
    print("[PASS] 1.3a Student cannot see or submit 'I Found Item' (strictly blocked with 403).")

    # User A creates a new Lost Item report
    user_a_item_name = "User A Math Course Notes Binder"
    res_a_report = client_a.post("/report", data={
        "item_name": user_a_item_name,
        "category": "Books & Stationery",
        "description": "Black binder with differential equations notes",
        "lost_location": "Math Block Room 102",
        "lost_date": "27-11-2026"
    }, follow_redirects=True)
    assert res_a_report.status_code == 200
    assert user_a_item_name.encode() in res_a_report.data

    with get_db_connection() as conn:
        row_a = conn.execute(
            "SELECT lost_item_id, user_id FROM lost_items WHERE item_name = ?", (user_a_item_name,)
        ).fetchone()
        assert row_a is not None
        user_a_report_id = row_a["lost_item_id"]
        assert row_a["user_id"] == 1
    print(f"[PASS] 1.3 User A submitted lost item report #{user_a_report_id} bound to user_id=1.")

    # User A checks My Reports
    res_a_myreports = client_a.get("/my-reports")
    assert res_a_myreports.status_code == 200
    assert user_a_item_name.encode() in res_a_myreports.data
    assert b"HP Laptop Charger 65W USB-C" in res_a_myreports.data
    assert b"MacBook Air M2 13-inch" not in res_a_myreports.data  # Sarah Chen's
    assert b"Wireless Presentation Clicker" not in res_a_myreports.data  # Prof. Jenkins'
    print("[PASS] 1.4 User A's /my-reports displays ONLY User A's reports.")

    # User A checks Notifications
    res_a_notifs = client_a.get("/notifications")
    assert res_a_notifs.status_code == 200
    assert b"Welcome to the University Lost" in res_a_notifs.data
    assert b"MacBook Air M2 has been found" not in res_a_notifs.data
    print("[PASS] 1.5 User A's /notifications displays strictly User A's notifications.")

    # User A (Student) Dashboard & Home must hide Found Inventory & Physical DBMS Architecture
    res_a_dash = client_a.get("/dashboard")
    assert res_a_dash.status_code == 200
    assert b"FOUND INVENTORY" not in res_a_dash.data
    assert b"Found Items Inventory" not in res_a_dash.data
    assert b"Physical DBMS Architecture" not in res_a_dash.data
    res_a_home = client_a.get("/")
    assert res_a_home.status_code == 200
    assert b"Recently Found Campus Items" not in res_a_home.data
    print("[PASS] 1.6 Student Dashboard & Home hide Found Inventory and Physical DBMS Architecture.")

    # -------------------------------------------------------------------------
    # STEP 2: User B (Sarah Chen - Student) Login & Actions
    # -------------------------------------------------------------------------
    print("\n--- [Phase 2: User B (Student - Sarah Chen)] ---")
    res_b_login = client_b.post("/login", data={
        "email": "schen@university.edu",
        "password": "student@123"
    }, follow_redirects=True)
    assert res_b_login.status_code == 200
    assert b"Welcome back, Sarah Chen!" in res_b_login.data
    print("[PASS] 2.1 User B (Sarah Chen) authenticated successfully.")

    # User B views Browse Items: Must see ONLY items reported by User B
    res_b_browse = client_b.get("/browse")
    assert res_b_browse.status_code == 200
    assert b"Silver Wrist Watch Seiko" in res_b_browse.data  # Item 3 (Sarah's)
    # Must NOT see User A's item or Prof. Jenkins' items
    assert b"Scientific Calculator TI-84 Plus" not in res_b_browse.data  # Item 1 (Rahul's)
    assert b"Water Bottle Hydro Flask" not in res_b_browse.data  # Item 2 (Prof. Jenkins')
    assert b"Black Leather Wallet" not in res_b_browse.data  # Item 4 (Marcus')
    assert b"Sony Wireless Headphones" not in res_b_browse.data  # Item 5 (Prof. Jenkins')
    print("[PASS] 2.2 User B sees ONLY their own reported found items on /browse (User A's items hidden).")

    # User B checks My Reports
    res_b_myreports = client_b.get("/my-reports")
    assert res_b_myreports.status_code == 200
    assert user_a_item_name.encode() not in res_b_myreports.data
    assert b"HP Laptop Charger" not in res_b_myreports.data
    assert b"MacBook Air M2 13-inch" in res_b_myreports.data
    print("[PASS] 2.3 User B /my-reports confirms User A's reports are completely invisible.")

    # User B creates a new lost report
    user_b_item_name = "User B Silver Keychain with Blue Whistle"
    res_b_report = client_b.post("/report", data={
        "item_name": user_b_item_name,
        "category": "Personal Belongings",
        "description": "Keychain with blue safety whistle",
        "lost_location": "Student Dining Hall",
        "lost_date": "27-11-2026"
    }, follow_redirects=True)
    assert res_b_report.status_code == 200

    with get_db_connection() as conn:
        row_b = conn.execute(
            "SELECT lost_item_id, user_id FROM lost_items WHERE item_name = ?", (user_b_item_name,)
        ).fetchone()
        assert row_b is not None
        user_b_report_id = row_b["lost_item_id"]
        assert row_b["user_id"] == 4
    print(f"[PASS] 2.4 User B submitted report #{user_b_report_id} bound to user_id=4.")

    # -------------------------------------------------------------------------
    # STEP 3: Faculty Role Visibility (Prof. Robert Jenkins)
    # -------------------------------------------------------------------------
    print("\n--- [Phase 3: Faculty Role (Prof. Robert Jenkins)] ---")
    client_faculty = app.test_client()
    res_fac_login = client_faculty.post("/login", data={
        "email": "rjenkins@university.edu",
        "password": "student@123"
    }, follow_redirects=True)
    assert res_fac_login.status_code == 200
    assert b"Prof. Robert Jenkins" in res_fac_login.data
    print("[PASS] 3.1 Faculty authenticated successfully.")

    # Faculty views Browse Items: Must see ONLY items reported by Prof. Jenkins
    res_fac_browse = client_faculty.get("/browse")
    assert res_fac_browse.status_code == 200
    # Jenkins reported item 2 (Water Bottle), item 5 (Headphones), item 7 (Travel Mug)
    assert b"Water Bottle Hydro Flask" in res_fac_browse.data
    assert b"Sony Wireless Headphones WH-1000XM4" in res_fac_browse.data
    assert b"Hydro Flask Travel Mug 16oz" in res_fac_browse.data
    # Must NOT see students' found items
    assert b"Scientific Calculator TI-84 Plus" not in res_fac_browse.data  # Rahul's
    assert b"Silver Wrist Watch Seiko" not in res_fac_browse.data  # Sarah's
    assert b"Black Leather Wallet" not in res_fac_browse.data  # Marcus'
    print("[PASS] 3.2 Faculty sees ONLY items reported by faculty account; student items are hidden.")

    # Faculty checks Report page: Must NOT see "I Found / Turned In an Item"
    res_fac_get_report = client_faculty.get("/report")
    assert res_fac_get_report.status_code == 200
    assert b"I Found / Turned In an Item" not in res_fac_get_report.data
    # Faculty attempting to submit found item must be blocked with 403
    res_fac_illegal_found = client_faculty.post("/report", data={
        "report_type": "found",
        "item_name": "Unauthorized Faculty Found Item",
        "found_location": "Physics Lab",
        "found_date": "28-11-2026"
    })
    assert res_fac_illegal_found.status_code == 403
    print("[PASS] 3.3 Faculty cannot see or submit 'I Found Item' (strictly blocked with 403).")

    # Faculty Dashboard & Home must hide Found Inventory & Physical DBMS Architecture
    res_fac_dash = client_faculty.get("/dashboard")
    assert res_fac_dash.status_code == 200
    assert b"FOUND INVENTORY" not in res_fac_dash.data
    assert b"Found Items Inventory" not in res_fac_dash.data
    assert b"Physical DBMS Architecture" not in res_fac_dash.data
    res_fac_home = client_faculty.get("/")
    assert res_fac_home.status_code == 200
    assert b"Recently Found Campus Items" not in res_fac_home.data
    print("[PASS] 3.4 Faculty Dashboard & Home hide Found Inventory and Physical DBMS Architecture.")

    # -------------------------------------------------------------------------
    # STEP 4: Admin Role Visibility & Management (Admin sees ALL)
    # -------------------------------------------------------------------------
    print("\n--- [Phase 4: Admin Role (Complete Campus-Wide Visibility)] ---")
    client_admin = app.test_client()
    res_admin_login = client_admin.post("/login", data={
        "email": "admin@university.edu",
        "password": "admin@123"
    }, follow_redirects=True)
    assert res_admin_login.status_code == 200
    assert b"Department Admin Dashboard" in res_admin_login.data
    print("[PASS] 4.1 Admin authenticated successfully.")

    # Admin opens Browse Items: MUST see ALL found items from all users and faculty
    res_admin_browse = client_admin.get("/browse")
    assert res_admin_browse.status_code == 200
    assert b"Campus Recovered Items" in res_admin_browse.data
    assert b"Scientific Calculator TI-84 Plus" in res_admin_browse.data  # Rahul's
    assert b"Water Bottle Hydro Flask" in res_admin_browse.data  # Jenkins'
    assert b"Silver Wrist Watch Seiko" in res_admin_browse.data  # Sarah's
    assert b"Black Leather Wallet" in res_admin_browse.data  # Marcus'
    assert b"Sony Wireless Headphones WH-1000XM4" in res_admin_browse.data  # Jenkins'
    assert b"Hydro Flask Travel Mug 16oz" in res_admin_browse.data  # Jenkins'
    print("[PASS] 4.2 Admin Browse Items displays ALL found items across all users and faculty.")

    # Admin checks Report page & Admin pages: Must NOT see "Report Lost Item", "I Lost an Item", or "My Reports"
    res_admin_get_report = client_admin.get("/report")
    assert res_admin_get_report.status_code == 200
    assert b"Register Found Item" in res_admin_get_report.data
    assert b"I Lost an Item" not in res_admin_get_report.data
    assert b"Report Lost Item" not in res_admin_get_report.data
    assert b"My Reports" not in res_admin_get_report.data
    # Admin cannot submit a personal lost item report via /report or /api/reports
    res_admin_lost_block = client_admin.post("/report", data={
        "report_type": "lost",
        "item_name": "Blocked Admin Lost Item",
        "lost_location": "Security Desk",
        "lost_date": "28-11-2026"
    })
    assert res_admin_lost_block.status_code == 403
    res_admin_api_lost_block = client_admin.post("/api/reports", json={
        "item_name": "Blocked Admin API Lost Item",
        "lost_location": "Security Desk",
        "lost_date": "28-11-2026"
    })
    assert res_admin_api_lost_block.status_code == 403
    # Admin /my-reports redirects to /admin
    res_admin_myreports = client_admin.get("/my-reports")
    assert res_admin_myreports.status_code == 302 and "/admin" in res_admin_myreports.location
    # Admin can submit a found item
    res_admin_found_post = client_admin.post("/report", data={
        "report_type": "found",
        "item_name": "Admin Test Discovered Calculator",
        "description": "Calculated test entry",
        "found_location": "Security Office",
        "found_date": "28-11-2026"
    }, follow_redirects=True)
    assert res_admin_found_post.status_code == 200
    print("[PASS] 4.3 Admin sees ONLY Register Found Item (Report Lost Item & My Reports removed for Admin).")

    # Admin Dashboard MUST show Found Inventory & Physical DBMS Architecture, without Report Lost Item or My Reports nav
    res_admin_dash = client_admin.get("/dashboard")
    assert res_admin_dash.status_code == 200
    assert b"FOUND INVENTORY" in res_admin_dash.data
    assert b"Found Items Inventory" in res_admin_dash.data
    assert b"Physical DBMS Architecture" in res_admin_dash.data
    assert b"Report Lost Item" not in res_admin_dash.data
    assert b'href="/my-reports"' not in res_admin_dash.data
    print("[PASS] 4.4 Admin Dashboard shows Found Inventory and Physical DBMS Architecture without Lost Report/My Reports nav.")

    # -------------------------------------------------------------------------
    # STEP 5: Security & Attack Vector Verification
    # -------------------------------------------------------------------------
    print("\n--- [Phase 5: Security & Attack Vector Protection] ---")

    # Attack 1: User B attempts query manipulation on /browse?user_id=1
    res_attack_browse = client_b.get("/browse?user_id=1")
    assert res_attack_browse.status_code == 403
    print("[PASS] 5.1 Blocked: /browse?user_id=1 correctly returns 403 Forbidden.")

    # Attack 2: User B attempts API query filter on another user's found items: GET /api/found-items?user_id=1
    res_attack_api_found = client_b.get("/api/found-items?user_id=1")
    assert res_attack_api_found.status_code == 403
    print("[PASS] 5.2 Blocked: API GET /api/found-items?user_id=1 returns 403 Forbidden.")

    # Attack 3: User B attempts direct API retrieval of User A's found item: GET /api/found-items/1
    res_attack_api_item = client_b.get("/api/found-items/1")
    assert res_attack_api_item.status_code == 403
    print("[PASS] 5.3 Blocked: API GET /api/found-items/1 returns 403 Forbidden.")

    # Verify User A CAN retrieve their own found item via API: GET /api/found-items/1
    res_a_api_item = client_a.get("/api/found-items/1")
    assert res_a_api_item.status_code == 200
    assert res_a_api_item.get_json()["item"]["item_name"] == "Scientific Calculator TI-84 Plus"
    print("[PASS] 5.4 Authorized: User A successfully accessed own found item via API /api/found-items/1.")

    # Verify Admin CAN retrieve any found item via API
    res_admin_item = client_admin.get("/api/found-items/1")
    assert res_admin_item.status_code == 200
    assert res_admin_item.get_json()["item"]["item_name"] == "Scientific Calculator TI-84 Plus"
    print("[PASS] 5.5 Authorized: Admin successfully accessed item via API /api/found-items/1.")

    # Attack 4: User B attempts to delete User A's found item: POST /browse/remove/1
    res_attack_del = client_b.post("/browse/remove/1", follow_redirects=True)
    assert res_attack_del.status_code in (403, 200)
    # Check item 1 still exists in database
    with get_db_connection() as conn:
        item_1 = conn.execute("SELECT * FROM found_items WHERE found_item_id = 1").fetchone()
        assert item_1 is not None, "Item 1 was unexpectedly deleted by unauthorized user!"
    print("[PASS] 5.6 Blocked: Unauthorized deletion attempt blocked; item remains secure in DB.")

    # Attack 5: User B attempts API deletion of User A's found item: DELETE /api/found-items/1
    res_attack_api_del = client_b.delete("/api/found-items/1")
    assert res_attack_api_del.status_code == 403
    with get_db_connection() as conn:
        item_1_still = conn.execute("SELECT * FROM found_items WHERE found_item_id = 1").fetchone()
        assert item_1_still is not None
    print("[PASS] 5.7 Blocked: API DELETE /api/found-items/1 returned 403 Forbidden.")

    # Attack 6: Unauthenticated API request blocked
    client_unauth = app.test_client()
    res_unauth = client_unauth.get("/api/found-items")
    assert res_unauth.status_code == 401
    print("[PASS] 5.8 Blocked: Unauthenticated request to /api/found-items returned 401 Unauthorized.")

    # -------------------------------------------------------------------------
    # CLEANUP TEST DATA
    # -------------------------------------------------------------------------
    with get_db_connection() as conn:
        conn.execute("DELETE FROM lost_items WHERE lost_item_id IN (?, ?)", (user_a_report_id, user_b_report_id))
        conn.execute("DELETE FROM found_items WHERE item_name = 'Admin Test Discovered Calculator'")
    print("\n[PASS] Cleanup: Temporary test records removed cleanly.")

    print("\n" + "=" * 75)
    print(" ALL ROLE-BASED BROWSE & USER ISOLATION TESTS PASSED (100% SUCCESS)!")
    print("=" * 75)


if __name__ == "__main__":
    run_isolation_tests()
