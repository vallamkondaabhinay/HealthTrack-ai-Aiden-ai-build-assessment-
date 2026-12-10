"""UI test using Streamlit's AppTest (skipped if streamlit is not installed)."""
import importlib.util
import sys
import unittest

from core.config import EMPTY_INPUT_MESSAGE, ROOT

sys.path.insert(0, str(ROOT))


@unittest.skipUnless(importlib.util.find_spec("streamlit"), "streamlit not installed")
class InputPageTest(unittest.TestCase):
    def test_empty_submit_shows_error(self):
        from streamlit.testing.v1 import AppTest

        at = AppTest.from_file(str(ROOT / "ui" / "input_page.py"), default_timeout=60).run()
        self.assertFalse(at.exception)
        at.button[0].click().run()
        self.assertEqual([e.value for e in at.error], [EMPTY_INPUT_MESSAGE])


if __name__ == "__main__":
    unittest.main()
