import unittest

from core.config import EMPTY_INPUT_MESSAGE, MAX_SYMPTOMS
from core.errors import ValidationError
from core.symptoms import parse_symptoms


class ParseSymptomsTest(unittest.TestCase):
    def test_empty_input_raises_required_message(self):
        for selected, text in [([], ""), (None, None), ([], "   "), ([""], " , ; ")]:
            with self.assertRaises(ValidationError) as ctx:
                parse_symptoms(selected, text)
            self.assertEqual(str(ctx.exception), EMPTY_INPUT_MESSAGE)

    def test_combines_selected_and_free_text(self):
        result = parse_symptoms(["fever"], "Cough, SORE   throat")
        self.assertEqual(result, ["fever", "cough", "sore throat"])

    def test_deduplicates_and_maps_synonyms(self):
        self.assertEqual(parse_symptoms(["fever"], "high temperature"), ["fever"])

    def test_rejects_unsafe_characters(self):
        with self.assertRaises(ValidationError):
            parse_symptoms([], "fever<script>")

    def test_rejects_overlong_symptom(self):
        with self.assertRaises(ValidationError):
            parse_symptoms([], "a" * 51)

    def test_rejects_too_many_symptoms(self):
        text = ",".join(f"symptom {chr(97 + i)}" for i in range(MAX_SYMPTOMS + 1))
        with self.assertRaises(ValidationError):
            parse_symptoms([], text)


if __name__ == "__main__":
    unittest.main()
