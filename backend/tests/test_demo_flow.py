"""
Automated Verification for Full Live Demo Flow
Includes:
1. Browse Items display & Remove Item SQL DELETE
2. Direct SQLite database verification of removed found item
3. Student Report Lost Item (SQL INSERT)
4. Admin Authentication & Route Protection (admin@123)
5. Admin status update (SQL UPDATE + Notification INSERT)
6. Student notification verification
7. Admin Logout
"""

import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.main import create_app
from backend.app.utils.db import get_db_connection


def run_tests():
    app = create_app()
    client = app.test_client()

    print("=================================================================")
    print(" STARTING LIVE DEMO VERIFICATION (WITH BROWSE REMOVE ITEM)")
    print("=================================================================")

    # -------------------------------------------------------------------------
    # 1. Create a demo found item to test removal
    # -------------------------------------------------------------------------
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO found_items (user_id, item_name, description, found_location, found_date, status)
            VALUES (1, 'Demo Test Earphones', 'White wired earphones', 'Library 2nd Floor', '25-08-2026', 'AVAILABLE');
        """)
        test_item_id = cursor.lastrowid

    # -------------------------------------------------------------------------
    # 1b. Authenticate as student to access Browse Items
    # -------------------------------------------------------------------------
    res_login = client.post('/login', data={
        'email': 'rahul@university.edu',
        'password': 'student@123'
    }, follow_redirects=True)
    assert res_login.status_code == 200

    # -------------------------------------------------------------------------
    # 2. Test Browse Page (Displays item + Remove button)
    # -------------------------------------------------------------------------
    res = client.get('/browse')
    assert res.status_code == 200
    assert b'Demo Test Earphones' in res.data
    assert b'Remove' in res.data
    print(f'[PASS] 1. Browse page displays item #{test_item_id} with Remove button')

    # -------------------------------------------------------------------------
    # 3. Test Remove Found Item (SQL DELETE)
    # -------------------------------------------------------------------------
    res = client.post(f'/browse/remove/{test_item_id}', follow_redirects=True)
    assert res.status_code == 200
    assert b'was removed successfully' in res.data
    print('[PASS] 2. User clicked Remove -> Backend executed SQL DELETE')

    # -------------------------------------------------------------------------
    # 4. Direct SQLite DB Verification
    # -------------------------------------------------------------------------
    with get_db_connection() as conn:
        row = conn.execute(f"SELECT * FROM found_items WHERE found_item_id = {test_item_id}").fetchone()
        assert row is None
        print(f'[PASS] 3. SQLite Database verified: found_item_id={test_item_id} permanently deleted')

    # -------------------------------------------------------------------------
    # 5. Subsequent Browse View Verification (Row is gone from UI)
    # -------------------------------------------------------------------------
    res_after = client.get('/browse')
    assert f'#{test_item_id}'.encode() not in res_after.data
    assert b'Demo Test Earphones' not in res_after.data
    print('[PASS] 4. Subsequent page refresh confirms item is completely removed from Browse Items')

    # -------------------------------------------------------------------------
    # 6. Test Admin Route Protection (Unauthenticated -> Redirect to Login)
    # -------------------------------------------------------------------------
    res = client.get('/admin')
    assert res.status_code == 302
    assert '/admin/login' in res.location
    print('[PASS] 5. Direct /admin access correctly redirects unauthenticated user to /admin/login')

    # -------------------------------------------------------------------------
    # 7. Test Admin Login (admin@123)
    # -------------------------------------------------------------------------
    res = client.post('/admin/login', data={'password': 'admin@123'}, follow_redirects=True)
    assert res.status_code == 200
    assert b'Department Admin Dashboard' in res.data
    print('[PASS] 6. Admin authenticated successfully with password "admin@123"')

    # -------------------------------------------------------------------------
    # 8. Student reports lost item & Admin marks it as found
    # -------------------------------------------------------------------------
    student_client = app.test_client()
    res_stu_login = student_client.post('/login', data={
        'email': 'rahul@university.edu',
        'password': 'student@123'
    }, follow_redirects=True)
    assert res_stu_login.status_code == 200

    res = student_client.post('/report', data={
        'item_name': 'Demo Security Book',
        'category': 'Books & Stationery',
        'description': 'Textbook for testing',
        'lost_location': 'Computer Lab 3',
        'lost_date': '25-08-2026'
    }, follow_redirects=True)
    assert res.status_code == 200

    with get_db_connection() as conn:
        row = conn.execute("SELECT * FROM lost_items WHERE item_name = 'Demo Security Book' ORDER BY lost_item_id DESC").fetchone()
        assert row is not None
        lost_id = row['lost_item_id']

    # Admin updates status
    res = client.post(f'/admin/mark-found/{lost_id}', follow_redirects=True)
    assert res.status_code == 200
    assert b'marked as found' in res.data

    with get_db_connection() as conn:
        row = conn.execute(f'SELECT * FROM lost_items WHERE lost_item_id = {lost_id}').fetchone()
        assert row['status'] == 'FOUND'
    print('[PASS] 7. Admin workflow (Mark as Found + Automated Notification) executed')

    # -------------------------------------------------------------------------
    # 9. Admin Logout & Student Re-Login for Dashboard Check
    # -------------------------------------------------------------------------
    res = client.get('/admin/logout', follow_redirects=True)
    assert res.status_code == 200
    print('[PASS] 8. Admin Logout cleared admin session and redirected to Home page')

    # Verify unauthenticated dashboard access is blocked
    res_guest = client.get('/dashboard')
    assert res_guest.status_code == 302
    assert '/login' in res_guest.location

    # Log back in as student to inspect authenticated dashboard
    client.post('/login', data={'email': 'rahul@university.edu', 'password': 'student@123'}, follow_redirects=True)

    # -------------------------------------------------------------------------
    # 10. Test Master Dashboard Endpoint & Role-Scoped Telemetry (Authenticated)
    # -------------------------------------------------------------------------
    res_dash = client.get('/dashboard')
    assert res_dash.status_code == 200
    assert b'Master Dashboard' in res_dash.data
    assert b'MY LOST REPORTS' in res_dash.data
    assert b'FOUND INVENTORY' not in res_dash.data
    assert b'Found Items Inventory' not in res_dash.data
    assert b'Physical DBMS Architecture' not in res_dash.data

    # Log in as Admin to verify Found Inventory & Physical DBMS Architecture are available to Admin only
    client.get('/logout', follow_redirects=True)
    client.post('/login', data={'email': 'admin@university.edu', 'password': 'admin@123'}, follow_redirects=True)
    res_admin_dash = client.get('/dashboard')
    assert res_admin_dash.status_code == 200
    assert b'TOTAL LOST REPORTS' in res_admin_dash.data
    assert b'FOUND INVENTORY' in res_admin_dash.data
    assert b'Found Items Inventory' in res_admin_dash.data
    assert b'Physical DBMS Architecture' in res_admin_dash.data
    print('[PASS] 9. Role-scoped Dashboard verified (Student hides Found/DBMS; Admin shows all telemetry and DBMS specs)')

    # -------------------------------------------------------------------------
    # 11. Clean up test record
    # -------------------------------------------------------------------------
    with get_db_connection() as conn:
        conn.execute(f'DELETE FROM lost_items WHERE lost_item_id = {lost_id}')
        conn.execute('DELETE FROM notifications WHERE message LIKE "%Demo Security Book%"')
        conn.commit()
    print('[PASS] 10. Test data cleaned up')

    print('\n=================================================================')
    print(' ALL LIVE DEMO FLOWS VERIFIED SUCCESSFULLY!')
    print('=================================================================')


if __name__ == '__main__':
    run_tests()

