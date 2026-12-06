"""
Backend Routes: Flask Blueprint & HTTP Request Handlers
Connects frontend requests to application services.
Enforces session-based Admin authentication.
Contains ZERO SQL queries and NO direct SQLite database connection.
"""

from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from backend.config import ADMIN_PASSWORD
from backend.app.services.lost_found_service import LostFoundService

routes_bp = Blueprint("routes", __name__)


def _is_safe_next_url(target: str) -> bool:
    """Ensures post-login redirect targets are strictly local relative paths."""
    return bool(target) and target.startswith("/") and not target.startswith("//") and "\\" not in target


def _set_user_session(user: dict) -> None:
    """Persists authenticated user metadata into Flask signed session."""
    session["user_id"] = user["user_id"]
    session["user_name"] = user["name"]
    session["user_email"] = user["email"]
    session["user_role"] = user["role"]
    if user.get("role") == "admin":
        session["is_admin"] = True


def _clear_auth_session() -> None:
    """Clears all user and admin authentication keys from session."""
    session.pop("user_id", None)
    session.pop("user_name", None)
    session.pop("user_email", None)
    session.pop("user_role", None)
    session.pop("is_admin", None)


def login_required(f):
    """Decorator ensuring only signed-in users can access portal pages."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user_id = session.get("user_id")
        if not user_id:
            if request.is_json or request.path.startswith("/api/"):
                return jsonify({"success": False, "error": "Authentication required."}), 401
            flash("Please sign in to access this page.", "error")
            return redirect(url_for("routes.login", next=request.path))
        user = LostFoundService.get_user_by_id(user_id)
        if not user:
            _clear_auth_session()
            if request.is_json or request.path.startswith("/api/"):
                return jsonify({"success": False, "error": "Session expired or invalid user."}), 401
            flash("Your session has expired. Please sign in again.", "error")
            return redirect(url_for("routes.login", next=request.path))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """Decorator ensuring that only authenticated admin sessions can access admin routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("user_id") or not session.get("is_admin"):
            if request.is_json or request.path.startswith("/api/"):
                return jsonify({"success": False, "error": "Admin clearance required."}), 403
            return redirect(url_for("routes.admin_login"))
        return f(*args, **kwargs)
    return decorated_function


@routes_bp.context_processor
def inject_global_data():
    """Injects unread notification count, active user info, and auth status into templates."""
    user_id = session.get("user_id")
    active_user = None
    if user_id:
        active_user = LostFoundService.get_user_by_id(user_id)
        if not active_user:
            _clear_auth_session()
            user_id = None

    # Strict single-source-of-truth authentication
    is_authenticated = bool(active_user)

    # An admin is ONLY valid if authenticated AND role is admin or verified session
    if is_authenticated and (active_user.get("role") == "admin" or session.get("is_admin")):
        is_admin = True
    else:
        is_admin = False
        session.pop("is_admin", None)

    unread_count = LostFoundService.get_unread_count(user_id) if user_id else 0

    if active_user:
        display_name = active_user["name"]
        user_email = active_user["email"]
        user_role = active_user["role"]
    else:
        display_name = "Guest"
        user_email = ""
        user_role = ""

    return {
        "current_user_name": display_name,
        "current_user_id": user_id,
        "current_user_email": user_email,
        "current_user_role": user_role,
        "is_authenticated": is_authenticated,
        "unread_notifications": unread_count,
        "is_admin": is_admin
    }


# =============================================================================
# USER REGISTRATION & LOGIN ROUTES
# =============================================================================

@routes_bp.route("/login", methods=["GET", "POST"])
def login():
    """User Login: Authenticates student, faculty, or admin account from SQLite."""
    if session.get("user_id"):
        return redirect(url_for("routes.dashboard"))

    next_url = request.args.get("next") or request.form.get("next") or ""
    email_value = ""

    if request.method == "POST":
        email_value = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        success, msg, user = LostFoundService.authenticate_user(email_value, password)
        if success and user:
            _set_user_session(user)
            flash(msg, "success")
            if _is_safe_next_url(next_url):
                return redirect(next_url)
            if user.get("role") == "admin":
                return redirect(url_for("routes.admin"))
            return redirect(url_for("routes.dashboard"))
        else:
            flash(msg, "error")

    return render_template("login.html", active_page="login", email=email_value, next_url=next_url)


@routes_bp.route("/register", methods=["GET", "POST"])
def register():
    """User Registration: Creates a new student or faculty account in SQLite."""
    if session.get("user_id"):
        return redirect(url_for("routes.dashboard"))

    form_data = {"name": "", "email": "", "role": "student"}

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        role = request.form.get("role", "student").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        form_data = {"name": name, "email": email, "role": role}

        success, msg, user = LostFoundService.register_user(
            name=name,
            email=email,
            password=password,
            confirm_password=confirm_password,
            role=role
        )
        if success and user:
            _set_user_session(user)
            flash(msg, "success")
            return redirect(url_for("routes.dashboard"))
        else:
            flash(msg, "error")

    return render_template("register.html", active_page="register", **form_data)


@routes_bp.route("/logout", methods=["GET", "POST"])
def logout():
    """User Logout: Clears active user and admin session."""
    _clear_auth_session()
    flash("You have been signed out.", "success")
    return redirect(url_for("routes.landing"))


# =============================================================================
# LANDING, DASHBOARD & PUBLIC ROUTES
# =============================================================================

@routes_bp.route("/")
def landing():
    """Public Landing Page: Portal overview, workflows, and quick actions."""
    landing_data = LostFoundService.get_landing_data(is_admin=bool(session.get("is_admin")))
    return render_template(
        "landing.html",
        active_page="landing",
        **landing_data
    )


@routes_bp.route("/dashboard")
@login_required
def dashboard():
    """Executive / Personal Dashboard: Scoped strictly to own data for users, full data for admin."""
    # Defend against URL manipulation: e.g. /dashboard?user_id=X
    requested_user_id = request.args.get("user_id", type=int)
    if requested_user_id and requested_user_id != session.get("user_id") and not session.get("is_admin"):
        flash("Unauthorized: You cannot inspect another user's personal dashboard.", "error")
        return redirect(url_for("routes.dashboard")), 403

    dashboard_data = LostFoundService.get_dashboard_data(
        user_id=session.get("user_id"),
        is_admin=bool(session.get("is_admin"))
    )
    return render_template(
        "dashboard.html",
        active_page="dashboard",
        **dashboard_data
    )


@routes_bp.route("/browse")
@login_required
def browse():
    """Page 1: Browse Found Items (Role-based visibility: Admin sees all; User/Faculty sees own)."""
    user_id = session.get("user_id")
    is_admin = bool(session.get("is_admin"))

    # Protect against query parameter manipulation: e.g. /browse?user_id=X
    requested_user_id = request.args.get("user_id", type=int)
    if requested_user_id and requested_user_id != user_id and not is_admin:
        flash("Unauthorized: You cannot view other users' reported items.", "error")
        return redirect(url_for("routes.browse")), 403

    items = LostFoundService.get_browse_items(user_id=user_id, is_admin=is_admin)
    return render_template("browse.html", items=items, active_page="browse", is_admin_view=is_admin)


@routes_bp.route("/browse/remove/<int:found_item_id>", methods=["POST"])
@login_required
def remove_found_item(found_item_id):
    """User Action: Permanently remove a found item from SQLite with ownership authorization."""
    user_id = session.get("user_id")
    is_admin = bool(session.get("is_admin"))
    success, msg = LostFoundService.remove_found_item(
        found_item_id=found_item_id,
        user_id=user_id,
        is_admin=is_admin
    )
    if success:
        flash(msg, "success")
    else:
        if "Unauthorized" in msg:
            flash(msg, "error")
            return redirect(url_for("routes.browse")), 403
        flash(msg, "error")
    return redirect(url_for("routes.browse"))


@routes_bp.route("/report", methods=["GET", "POST"])
@login_required
def report():
    """Page 2: Lost item report for Students/Faculty; Found item registration strictly for Admin."""
    is_admin = bool(session.get("is_admin"))
    mode = "found" if is_admin else "lost"

    if request.method == "POST":
        payload = request.get_json(silent=True) if request.is_json else request.form
        report_type = (payload.get("report_type") or mode).strip().lower()
        item_name = (payload.get("item_name") or "").strip()
        description = (payload.get("description") or "").strip()

        if is_admin and report_type != "found":
            if request.is_json:
                return jsonify({"success": False, "error": "Unauthorized: Administrators do not submit lost item reports."}), 403
            flash("Unauthorized: Administrators manage reports from the Admin Console and only register found items.", "error")
            return redirect(url_for("routes.report")), 403

        if report_type == "found":
            # Found item registration is restricted strictly to administrators
            if not is_admin:
                if request.is_json:
                    return jsonify({"success": False, "error": "Unauthorized: Only administrators can register found items."}), 403
                flash("Unauthorized: Only administrators can register found items.", "error")
                return redirect(url_for("routes.report")), 403

            found_location = (payload.get("found_location") or payload.get("lost_location") or "").strip()
            found_date = (payload.get("found_date") or payload.get("lost_date") or "").strip()

            success, msg, item_id = LostFoundService.report_found_item(
                user_id=session["user_id"],
                item_name=item_name,
                description=description,
                found_location=found_location,
                found_date=found_date
            )

            if request.is_json:
                if success:
                    return jsonify({"success": True, "message": msg, "found_item_id": item_id}), 201
                return jsonify({"success": False, "error": msg}), 400

            if success:
                flash(f"Thank you! Found item '{item_name}' was recorded successfully.", "success")
                return redirect(url_for("routes.browse"))
            else:
                flash(f"{msg}", "error")
        else:
            category = (payload.get("category") or "General").strip()
            lost_location = (payload.get("lost_location") or payload.get("found_location") or "").strip()
            lost_date = (payload.get("lost_date") or payload.get("found_date") or "").strip()

            # NEVER trust any user_id passed in the payload; strictly bind to authenticated session
            success, msg, item_id = LostFoundService.report_lost_item(
                user_id=session["user_id"],
                item_name=item_name,
                category=category,
                description=description,
                lost_location=lost_location,
                lost_date=lost_date
            )

            if request.is_json:
                if success:
                    return jsonify({"success": True, "message": msg, "lost_item_id": item_id}), 201
                return jsonify({"success": False, "error": msg}), 400

            if success:
                flash(f"Your lost item report for '{item_name}' has been submitted successfully.", "success")
                return redirect(url_for("routes.my_reports"))
            else:
                flash(f"{msg}", "error")

    return render_template("report.html", active_page="report", default_mode=mode)


@routes_bp.route("/report-found")
@login_required
def report_found():
    """Quick link to report a found/turned-in item (Restricted to Admin)."""
    if not session.get("is_admin"):
        flash("Unauthorized: Only administrators can register found items.", "error")
        return redirect(url_for("routes.report")), 403
    return redirect(url_for("routes.report", type="found"))


@routes_bp.route("/my-reports")
@login_required
def my_reports():
    """Page 3: Student/Faculty Lost Reports. Admin is redirected to the Admin Console."""
    if session.get("is_admin"):
        return redirect(url_for("routes.admin"))

    # Defend against URL manipulation: e.g. /my-reports?user_id=X
    requested_user_id = request.args.get("user_id", type=int)
    if requested_user_id and requested_user_id != session.get("user_id"):
        flash("Unauthorized: You cannot view another user's private reports.", "error")
        return redirect(url_for("routes.my_reports")), 403

    reports = LostFoundService.get_student_reports(session["user_id"])
    return render_template("my_reports.html", reports=reports, active_page="my_reports")


@routes_bp.route("/reports/<int:lost_item_id>")
@login_required
def view_report(lost_item_id: int):
    """Direct URL access to a single report with strict ownership authorization."""
    item = LostFoundService.get_user_report_by_id(
        user_id=session["user_id"],
        lost_item_id=lost_item_id,
        is_admin=bool(session.get("is_admin"))
    )
    if not item:
        # Check if the report exists at all to distinguish between 404 and 403
        from backend.app.repositories.lost_found_repo import LostFoundRepository
        raw_item = LostFoundRepository.get_lost_item_by_id(lost_item_id)
        if raw_item and raw_item["user_id"] != session["user_id"] and not session.get("is_admin"):
            flash("Unauthorized: You do not have permission to view another user's report.", "error")
            return redirect(url_for("routes.my_reports")), 403
        flash("Report not found.", "error")
        return redirect(url_for("routes.my_reports")), 404

    return render_template("my_reports.html", reports=[item], active_page="my_reports")


@routes_bp.route("/notifications")
@login_required
def notifications():
    """Page 4: Student Notifications. Returns strictly the authenticated user's notifications."""
    # Defend against URL manipulation: e.g. /notifications?user_id=X
    requested_user_id = request.args.get("user_id", type=int)
    if requested_user_id and requested_user_id != session.get("user_id") and not session.get("is_admin"):
        flash("Unauthorized: You cannot view another user's private notifications.", "error")
        return redirect(url_for("routes.notifications")), 403

    user_notifications = LostFoundService.get_notifications(session["user_id"])
    return render_template("notifications.html", notifications=user_notifications, active_page="notifications")


# =============================================================================
# SECURE REST API ENDPOINTS FOR REPORTS & NOTIFICATIONS
# =============================================================================

@routes_bp.route("/api/reports", methods=["GET"])
def api_get_reports():
    """
    API endpoint: Fetches lost item reports.
    Enforces user isolation and role permissions:
    - 401 if unauthenticated
    - 403 if regular user attempts to access other user's data (?user_id=X)
    - Non-admins receive strictly their own reports
    - Admins receive all campus reports (or filtered by user_id if supplied)
    """
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "error": "Authentication required."}), 401

    is_admin = bool(session.get("is_admin"))
    requested_user_id = request.args.get("user_id", type=int)

    if requested_user_id and requested_user_id != user_id and not is_admin:
        return jsonify({"success": False, "error": "Forbidden: You cannot access other users' reports."}), 403

    if is_admin and not requested_user_id:
        reports = LostFoundService.get_admin_reports()
    else:
        target_id = requested_user_id if (is_admin and requested_user_id) else user_id
        reports = LostFoundService.get_student_reports(target_id)

    return jsonify({"success": True, "reports": reports}), 200


@routes_bp.route("/api/reports/<int:lost_item_id>", methods=["GET"])
def api_get_report_by_id(lost_item_id: int):
    """
    API endpoint: Fetches a single lost item report.
    - 401 if unauthenticated
    - 404 if report does not exist
    - 403 if report belongs to another user and requester is not admin
    - 200 with report payload if authorized
    """
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "error": "Authentication required."}), 401

    from backend.app.repositories.lost_found_repo import LostFoundRepository
    item = LostFoundRepository.get_lost_item_by_id(lost_item_id)
    if not item:
        return jsonify({"success": False, "error": "Report not found."}), 404

    is_admin = bool(session.get("is_admin"))
    if not is_admin and item["user_id"] != user_id:
        return jsonify({"success": False, "error": "Forbidden: You are not authorized to view this report."}), 403

    return jsonify({"success": True, "report": item}), 200


@routes_bp.route("/api/reports", methods=["POST"])
def api_create_report():
    """
    API endpoint: Submits a lost item report.
    Strictly ignores any spoofed user_id in the body and binds to session['user_id'].
    """
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "error": "Authentication required."}), 401
    if session.get("is_admin"):
        return jsonify({"success": False, "error": "Unauthorized: Administrators do not submit lost item reports."}), 403

    payload = request.get_json(silent=True) or request.form
    item_name = (payload.get("item_name") or "").strip()
    category = (payload.get("category") or "General").strip()
    description = (payload.get("description") or "").strip()
    lost_location = (payload.get("lost_location") or "").strip()
    lost_date = (payload.get("lost_date") or "").strip()

    success, msg, item_id = LostFoundService.report_lost_item(
        user_id=user_id,
        item_name=item_name,
        category=category,
        description=description,
        lost_location=lost_location,
        lost_date=lost_date
    )
    if success:
        return jsonify({"success": True, "message": msg, "lost_item_id": item_id}), 201
    return jsonify({"success": False, "error": msg}), 400


@routes_bp.route("/api/notifications", methods=["GET"])
def api_get_notifications():
    """
    API endpoint: Fetches current user's notifications.
    - 401 if unauthenticated
    - 403 if regular user attempts to access other user's notifications via ?user_id=X
    """
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "error": "Authentication required."}), 401

    requested_user_id = request.args.get("user_id", type=int)
    if requested_user_id and requested_user_id != user_id and not session.get("is_admin"):
        return jsonify({"success": False, "error": "Forbidden: You cannot access other users' notifications."}), 403

    user_notifications = LostFoundService.get_notifications(user_id)
    return jsonify({"success": True, "notifications": user_notifications}), 200


@routes_bp.route("/api/found-items", methods=["GET"])
def api_get_found_items():
    """
    API endpoint: Fetches found items according to role:
    - Admin: receives all found items from all users across campus.
    - Normal User / Faculty: receives strictly items they personally reported.
    - 401 if unauthenticated.
    - 403 if non-admin attempts cross-user query via ?user_id=X.
    """
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "error": "Authentication required."}), 401

    is_admin = bool(session.get("is_admin"))
    requested_user_id = request.args.get("user_id", type=int)

    if requested_user_id and requested_user_id != user_id and not is_admin:
        return jsonify({"success": False, "error": "Forbidden: You cannot access other users' items."}), 403

    target_id = requested_user_id if (is_admin and requested_user_id) else user_id
    if is_admin and not requested_user_id:
        items = LostFoundService.get_browse_items(is_admin=True)
    else:
        items = LostFoundService.get_browse_items(user_id=target_id, is_admin=False)

    return jsonify({"success": True, "items": items}), 200


@routes_bp.route("/api/found-items/<int:found_item_id>", methods=["GET"])
def api_get_found_item_by_id(found_item_id: int):
    """
    API endpoint: Fetches a single found item record.
    - 401 if unauthenticated.
    - 404 if not found.
    - 403 if item belongs to another user and requester is not admin.
    - 200 with item JSON if authorized.
    """
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "error": "Authentication required."}), 401

    from backend.app.repositories.lost_found_repo import LostFoundRepository
    item = LostFoundRepository.get_found_item_by_id(found_item_id)
    if not item:
        return jsonify({"success": False, "error": "Item not found."}), 404

    is_admin = bool(session.get("is_admin"))
    if not is_admin and item.get("user_id") != user_id:
        return jsonify({"success": False, "error": "Forbidden: You are not authorized to view this item."}), 403

    return jsonify({"success": True, "item": item}), 200


@routes_bp.route("/api/found-items/<int:found_item_id>", methods=["DELETE"])
@routes_bp.route("/api/found-items/remove/<int:found_item_id>", methods=["POST"])
def api_remove_found_item(found_item_id: int):
    """API endpoint: Removes a found item with role-based ownership validation."""
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "error": "Authentication required."}), 401

    is_admin = bool(session.get("is_admin"))
    success, msg = LostFoundService.remove_found_item(
        found_item_id=found_item_id,
        user_id=user_id,
        is_admin=is_admin
    )
    if success:
        return jsonify({"success": True, "message": msg}), 200
    if "Unauthorized" in msg:
        return jsonify({"success": False, "error": msg}), 403
    return jsonify({"success": False, "error": msg}), 400



# =============================================================================
# ADMIN AUTHENTICATION & MANAGEMENT ROUTES
# =============================================================================

@routes_bp.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    """Admin Login: Authenticates administrator password."""
    if session.get("is_admin") and session.get("user_id"):
        return redirect(url_for("routes.admin"))

    if request.method == "POST":
        password = request.form.get("password", "")
        if password == ADMIN_PASSWORD:
            admin_user = LostFoundService.get_admin_user()
            if admin_user:
                _set_user_session(admin_user)
            session["is_admin"] = True
            return redirect(url_for("routes.admin"))
        else:
            flash("Invalid admin password.", "error")

    return render_template("admin_login.html", active_page="admin")


@routes_bp.route("/admin/logout")
def admin_logout():
    """Admin Logout: Clears admin session and redirects to Home landing page."""
    _clear_auth_session()
    return redirect(url_for("routes.landing"))


@routes_bp.route("/api/admin/unlock", methods=["POST"])
def api_admin_unlock():
    """API endpoint: Verify admin credentials with instant JSON feedback."""
    payload = request.get_json(silent=True) or request.form
    password = payload.get("password", "")
    if password == ADMIN_PASSWORD:
        admin_user = LostFoundService.get_admin_user()
        if admin_user:
            _set_user_session(admin_user)
        session["is_admin"] = True
        return jsonify({"success": True, "message": "Admin credentials authenticated successfully."})
    return jsonify({"success": False, "message": "Invalid admin password. Try 'admin@123'"}), 401


@routes_bp.route("/api/admin/lock", methods=["POST"])
def api_admin_lock():
    """API endpoint: Lock admin clearance from the dashboard."""
    _clear_auth_session()
    return jsonify({"success": True, "message": "Admin clearance locked."})



@routes_bp.route("/admin")
@admin_required
def admin():
    """Admin Dashboard: Accessible only after authentication. Shows all reports & registered users."""
    reports = LostFoundService.get_admin_reports()
    users = LostFoundService.get_all_users_directory()
    return render_template("admin.html", reports=reports, users=users, active_page="admin")


@routes_bp.route("/admin/mark-found/<int:lost_item_id>", methods=["POST"])
@admin_required
def mark_found(lost_item_id):
    """Admin Action: Mark item as FOUND (Protected route)."""
    success, msg = LostFoundService.mark_lost_item_as_found(lost_item_id)
    if success:
        flash("Item has been marked as found and the student has been notified.", "success")
    else:
        flash(f"{msg}", "error")
    return redirect(url_for("routes.admin"))
