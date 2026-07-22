import frappe
from typing import Any, Dict, List

class BaseRepository:
    """Base class for data access repositories."""
    
    def __init__(self, doctype: str):
        self.doctype = doctype

    def get(self, name: str) -> Any:
        """Fetch a single document by name."""
        return frappe.get_doc(self.doctype, name)

    def get_all(self, filters: Dict[str, Any] = None) -> List[Any]:
        """Fetch multiple documents with filters."""
        return frappe.get_all(self.doctype, filters=filters)
