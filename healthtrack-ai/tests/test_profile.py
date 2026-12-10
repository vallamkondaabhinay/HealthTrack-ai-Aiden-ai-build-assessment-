import unittest

from core.errors import ValidationError
from core.profile import DEFAULT_GENDER, GENDER_OPTIONS, parse_profile


class ParseProfileTest(unittest.TestCase):
    def test_gender_options(self):
        self.assertEqual(GENDER_OPTIONS, ("Female", "Male", "Prefer not to say"))

    def test_all_fields_optional(self):
        profile = parse_profile("", None, None)
        self.assertIsNone(profile.name)
        self.assertIsNone(profile.age)
        self.assertEqual(profile.gender, DEFAULT_GENDER)

    def test_valid_profile_is_cleaned(self):
        profile = parse_profile("  Abhinay   Kumar ", 24.0, "Male")
        self.assertEqual((profile.name, profile.age, profile.gender), ("Abhinay Kumar", 24, "Male"))

    def test_rejects_bad_name(self):
        for bad in ["<script>", "Bob123", "x" * 61]:
            with self.assertRaises(ValidationError):
                parse_profile(bad, None, "Male")

    def test_rejects_bad_age(self):
        for bad in [-1, 121, 25.5, "abc"]:
            with self.assertRaises(ValidationError):
                parse_profile("Sam", bad, "Male")

    def test_rejects_unknown_gender(self):
        with self.assertRaises(ValidationError):
            parse_profile("Sam", 30, "Other")


if __name__ == "__main__":
    unittest.main()