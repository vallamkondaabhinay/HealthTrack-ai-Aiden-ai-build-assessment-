"""Domain exceptions. The UI maps each one to a user-friendly message."""


class ValidationError(ValueError):
    """The user's input is invalid (e.g. no symptoms entered)."""


class PredictionError(RuntimeError):
    """The model could not produce predictions."""
