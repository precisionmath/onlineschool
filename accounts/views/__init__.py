from .auth_views import RoleBasedLoginView, logout_view, register_view
from .dashboard_views import (
    dashboard,
    report_detail,
    lesson_detail,
    lesson_create,
    lesson_edit,
)

__all__ = [
    "RoleBasedLoginView",
    "logout_view",
    "register_view",
    "dashboard",
    "report_detail",
    "lesson_detail",
    "lesson_create",
    "lesson_edit",
]
