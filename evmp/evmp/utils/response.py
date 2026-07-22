import frappe
from typing import Any

def success(data: Any = None, message: str = "Success"):
    """Standardized successful response format."""
    frappe.response["status"] = "success"
    frappe.response["message"] = message
    if data is not None:
        frappe.response["data"] = data

def error(message: str = "Error", status_code: int = 400):
    """Standardized error response format."""
    frappe.response["status"] = "error"
    frappe.response["message"] = message
    frappe.local.response['http_status_code'] = status_code
