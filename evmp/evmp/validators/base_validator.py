class BaseValidator:
    """Base class for domain object validation."""
    def validate(self, payload: dict) -> None:
        """Override to implement validation logic."""
        pass
