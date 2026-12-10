"""Optional patient details (name, age, gender).

These are stored with saved results and shown on the results page.
They are NOT used as model features (the mock dataset has no age/gender signal).
"""
from dataclasses import dataclass

from .config import MAX_AGE, MAX_NAME_LENGTH, MIN_AGE
from .errors import ValidationError

GENDER_OPTIONS = ("Female", "Male", "Prefer not to say")
DEFAULT_GENDER = "Prefer not to say"


@dataclass(frozen=True)
class PatientProfile:
    name: str | None
    age: int | None
    gender: str


def parse_profile(name: str | None, age, gender: str | None = DEFAULT_GENDER) -> PatientProfile:
    clean_name = " ".join((name or "").split())
    if clean_name:
        if len(clean_name) > MAX_NAME_LENGTH:
            raise ValidationError(f"Name must be {MAX_NAME_LENGTH} characters or fewer")
        if not all(c.isalpha() or c in " .'-" for c in clean_name):
            raise ValidationError(
                "Name may only contain letters, spaces, hyphens, apostrophes and periods"
            )

    age_value = None
    if age is not None and age != "":
        try:
            as_float = float(age)
            if not as_float.is_integer():
                raise ValueError
            age_value = int(as_float)
        except (TypeError, ValueError):
            raise ValidationError("Age must be a whole number") from None
        if not MIN_AGE <= age_value <= MAX_AGE:
            raise ValidationError(f"Age must be between {MIN_AGE} and {MAX_AGE}")

    gender = gender or DEFAULT_GENDER
    if gender not in GENDER_OPTIONS:
        raise ValidationError("Please choose a valid gender option")
    return PatientProfile(clean_name or None, age_value, gender)