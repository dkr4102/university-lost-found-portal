"""
Application / Business Logic Layer
Orchestrates business workflows, validates input, and directs repository operations.
Completely decoupled from presentation templates and database connection drivers.
"""

import re
from typing import List, Dict, Any, Tuple, Optional
from werkzeug.security import generate_password_hash, check_password_hash
from backend.app.repositories.lost_found_repo import LostFoundRepository

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
ALLOWED_REGISTRATION_ROLES = ("student", "faculty")


class LostFoundService:
    """Service providing business logic for Lost & Found portal."""

    DEMO_STUDENT_ID = 1  # Rahul (Student)
    DEMO_ADMIN_ID = 2    # Lost & Found Department (Admin)

    # -------------------------------------------------------------------------
    # Authentication & User Account Management
    # -------------------------------------------------------------------------
    @classmethod
    def register_user(
        cls,
        name: str,
        email: str,
        password: str,
        confirm_password: str,
        role: str = "student"
    ) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Validates registration details, enforces unique email, hashes password,
        inserts the user into SQLite, and sends a welcome notification.
        """
        clean_name = (name or "").strip()
        clean_email = (email or "").strip().lower()
        clean_role = (role or "student").strip().lower()

        if len(clean_name) < 2:
            return False, "Full name must be at least 2 characters.", None

        if not clean_email or not EMAIL_REGEX.match(clean_email):
            return False, "Please enter a valid university email address.", None

        if clean_role not in ALLOWED_REGISTRATION_ROLES:
            return False, "Role must be either Student or Faculty.", None

        if not password or len(password) < 6:
            return False, "Password must be at least 6 characters long.", None

        if password != confirm_password:
            return False, "Passwords do not match.", None

        if LostFoundRepository.get_user_by_email(clean_email):
            return False, "An account with this email is already registered.", None

        password_hash = generate_password_hash(password)
        new_user_id = LostFoundRepository.insert_user(
            name=clean_name,
            email=clean_email,
            password_hash=password_hash,
            role=clean_role
        )

        LostFoundRepository.insert_notification(
            new_user_id,
            f"Welcome to the University Lost & Found portal, {clean_name}! Your {clean_role} account is active."
        )

        user = LostFoundRepository.get_user_by_id(new_user_id)
        return True, f"Account created successfully! Welcome, {clean_name}.", user

    @classmethod
    def authenticate_user(cls, email: str, password: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """
        Verifies user credentials against the SQLite users table using salted hash verification.
        """
        clean_email = (email or "").strip().lower()
        if not clean_email or not password:
            return False, "Email and password are required.", None

        user = LostFoundRepository.get_user_by_email(clean_email)
        if not user or not user.get("password_hash"):
            return False, "Invalid email or password.", None

        if not check_password_hash(user["password_hash"], password):
            return False, "Invalid email or password.", None

        safe_user = {
            "user_id": user["user_id"],
            "name": user["name"],
            "email": user["email"],
            "role": user["role"],
            "created_at": user.get("created_at")
        }
        return True, f"Welcome back, {user['name']}!", safe_user

    @classmethod
    def get_user_by_id(cls, user_id: int) -> Optional[Dict[str, Any]]:
        """Returns public profile details for an authenticated user."""
        return LostFoundRepository.get_user_by_id(user_id)

    @classmethod
    def get_admin_user(cls) -> Optional[Dict[str, Any]]:
        """Returns the primary admin user account from the database."""
        return LostFoundRepository.get_first_admin_user()

    @classmethod
    def get_browse_items(cls, user_id: Optional[int] = None, is_admin: bool = False) -> List[Dict[str, Any]]:
        """
        Retrieves list of found items based on user role:
        - Admin: sees ALL found items reported by all users and faculty across campus.
        - Normal User / Faculty: sees ONLY found items they personally reported or added.
        """
        if is_admin:
            return LostFoundRepository.get_available_found_items()
        if user_id:
            return LostFoundRepository.get_available_found_items_by_user(user_id)
        return []

    @classmethod
    def get_found_item_by_id(cls, found_item_id: int, user_id: Optional[int] = None, is_admin: bool = False) -> Optional[Dict[str, Any]]:
        """
        Retrieves single found item enforcing role-based access:
        - Admin can access any found item across campus.
        - Non-admins can strictly access only items they reported.
        """
        if is_admin:
            return LostFoundRepository.get_found_item_by_id(found_item_id)
        if user_id:
            return LostFoundRepository.get_found_item_by_user_and_id(user_id, found_item_id)
        return None

    @classmethod
    def remove_found_item(cls, found_item_id: int, user_id: Optional[int] = None, is_admin: bool = False) -> Tuple[bool, str]:
        """
        Removes a found item from SQLite database with role-based ownership validation:
        - Admin can remove any available found item.
        - Normal users/faculty can strictly remove only found items they personally reported.
        """
        item = LostFoundRepository.get_found_item_by_id(found_item_id)
        if not item:
            return False, "Item not found."

        if item.get("status") != "AVAILABLE":
            return False, "Only available items can be removed."

        # Ownership authorization check: non-admin can only remove their own found items
        if not is_admin and item.get("user_id") != user_id:
            return False, "Unauthorized: You can only remove found items you personally reported."

        deleted = LostFoundRepository.delete_found_item(found_item_id)
        if deleted:
            return True, f"Found item '{item['item_name']}' was removed successfully."
        return False, "Failed to remove the found item."

    @classmethod
    def report_found_item(cls, user_id: int, item_name: str, description: str,
                          found_location: str, found_date: str) -> Tuple[bool, str, int]:
        """
        Registers a new found item bound strictly to user_id.
        """
        if not user_id:
            return False, "Authenticated user ID is required.", 0
        if not item_name or not item_name.strip():
            return False, "Item name is required.", 0
        if not found_location or not found_location.strip():
            return False, "Found location is required.", 0
        if not found_date or not found_date.strip():
            return False, "Found date is required.", 0

        new_id = LostFoundRepository.insert_found_item(
            user_id=user_id,
            item_name=item_name.strip(),
            description=description.strip() if description else "",
            found_location=found_location.strip(),
            found_date=found_date.strip(),
            status="AVAILABLE"
        )
        return True, f"Found item '{item_name}' registered successfully.", new_id

    @classmethod
    def report_lost_item(cls, user_id: int, item_name: str, category: str,
                         description: str, lost_location: str, lost_date: str) -> Tuple[bool, str, int]:
        """
        Validates input, checks user identity against database, and triggers SQL INSERT into lost_items.
        Enforces user ownership at the business logic layer.
        """
        if not user_id:
            return False, "Authenticated user ID is required.", 0

        user = LostFoundRepository.get_user_by_id(user_id)
        if not user:
            return False, "Invalid or nonexistent user account.", 0

        if not item_name or not item_name.strip():
            return False, "Item name is required.", 0
        if not lost_location or not lost_location.strip():
            return False, "Lost location is required.", 0
        if not lost_date or not lost_date.strip():
            return False, "Lost date is required.", 0

        # Execute insertion via repository
        new_id = LostFoundRepository.insert_lost_item(
            user_id=user_id,
            item_name=item_name.strip(),
            category=category.strip() if category else "General",
            description=description.strip() if description else "",
            lost_location=lost_location.strip(),
            lost_date=lost_date.strip()
        )
        return True, f"Lost item report for '{item_name}' registered successfully.", new_id

    @classmethod
    def get_user_report_by_id(cls, user_id: int, lost_item_id: int, is_admin: bool = False) -> Optional[Dict[str, Any]]:
        """
        Returns lost item report details enforcing authorization:
        - Admin can access any report across the campus.
        - Regular users can strictly access only their own reports.
        """
        if is_admin:
            return LostFoundRepository.get_lost_item_by_id(lost_item_id)
        return LostFoundRepository.get_lost_item_by_user_and_id(user_id, lost_item_id)

    @classmethod
    def get_student_reports(cls, user_id: int) -> List[Dict[str, Any]]:
        """Returns all lost items reported by student."""
        return LostFoundRepository.get_lost_items_by_user(user_id)

    @classmethod
    def get_admin_reports(cls) -> List[Dict[str, Any]]:
        """Returns all lost reports with student details using relational JOIN."""
        return LostFoundRepository.get_all_lost_reports_with_user()

    @classmethod
    def mark_lost_item_as_found(cls, lost_item_id: int) -> Tuple[bool, str]:
        """
        Business transaction:
        1. Updates status of lost item to 'FOUND'
        2. Creates an automated notification for the student
        """
        item = LostFoundRepository.get_lost_item_by_id(lost_item_id)
        if not item:
            return False, "Lost item record not found."

        # Update status
        updated = LostFoundRepository.update_lost_item_status(lost_item_id, "FOUND")
        if not updated:
            return False, "Failed to update item status."

        # Dispatch notification to student
        notification_msg = f"Your {item['item_name']} has been found. Please visit the Lost & Found Department."
        LostFoundRepository.insert_notification(item["user_id"], notification_msg)

        return True, f"Item #{lost_item_id} ('{item['item_name']}') marked as FOUND. Notification sent to student."

    @classmethod
    def get_notifications(cls, user_id: int) -> List[Dict[str, Any]]:
        """Returns student notifications and marks them as read."""
        notifications = LostFoundRepository.get_notifications_for_user(user_id)
        LostFoundRepository.mark_notifications_as_read(user_id)
        return notifications

    @classmethod
    def get_unread_count(cls, user_id: int) -> int:
        """Returns unread notification badge count."""
        return LostFoundRepository.get_unread_notification_count(user_id)

    @classmethod
    def get_landing_data(cls, is_admin: bool = False) -> Dict[str, Any]:
        """Returns public summary metrics and admin-only found item previews for the landing page."""
        aggregates = LostFoundRepository.get_dashboard_aggregates()
        recent_found = LostFoundRepository.get_available_found_items()[:4] if is_admin else []
        return {
            "aggregates": aggregates,
            "recent_found": recent_found
        }

    @classmethod
    def get_all_users_directory(cls) -> List[Dict[str, Any]]:
        """Returns all registered users from the database (Admin only)."""
        return LostFoundRepository.get_all_users_with_stats()

    @classmethod
    def get_dashboard_data(cls, user_id: Optional[int] = None, is_admin: bool = False) -> Dict[str, Any]:
        """
        Returns dashboard metrics and registries:
        - Admin: full system-wide registries, found inventory, and physical DBMS specs.
        - Signed-in user (Student / Faculty): strictly their own lost reports, account record, and notifications
          (Found items inventory and Physical DBMS Architecture are hidden from Student/Faculty roles).
        - Guest: summary counts only.
        """
        if is_admin:
            from backend.app.utils.db import get_internal_metadata

            return {
                "dashboard_scope": "admin",
                "aggregates": LostFoundRepository.get_dashboard_aggregates(),
                "lost_items": LostFoundRepository.get_all_lost_reports_with_user(),
                "found_items": LostFoundRepository.get_all_found_items(),
                "users": LostFoundRepository.get_all_users_with_stats(),
                "notifications": LostFoundRepository.get_all_notifications_with_users(),
                "db_metadata": get_internal_metadata()
            }

        if user_id:
            return {
                "dashboard_scope": "user",
                "aggregates": LostFoundRepository.get_user_dashboard_aggregates(user_id),
                "lost_items": LostFoundRepository.get_user_lost_reports_with_user(user_id),
                "found_items": [],
                "users": LostFoundRepository.get_single_user_with_stats(user_id),
                "notifications": LostFoundRepository.get_user_notifications_with_user(user_id),
                "db_metadata": None
            }

        return {
            "dashboard_scope": "guest",
            "aggregates": LostFoundRepository.get_dashboard_aggregates(),
            "lost_items": [],
            "found_items": [],
            "users": [],
            "notifications": [],
            "db_metadata": None
        }

