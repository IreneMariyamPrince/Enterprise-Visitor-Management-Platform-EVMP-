import frappe
from typing import Dict, Any

class EventDispatcher:
    """Internal Pub/Sub for Domain Events."""
    
    @staticmethod
    def publish(event_name: str, payload: Dict[str, Any]):
        """Publish an event to be handled by registered listeners."""
        # Placeholder for event publishing logic
        frappe.logger("evmp").debug(f"Event dispatched: {event_name} with payload: {payload}")
