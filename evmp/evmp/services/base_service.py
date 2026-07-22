import frappe
from typing import Any, Dict

class BaseService:
    """Base class for all business services."""
    
    def __init__(self, context: Dict[str, Any] = None):
        self.context = context or {}
