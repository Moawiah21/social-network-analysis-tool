"""A lightweight startup check for the Streamlit application."""
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class StreamlitSmokeTests(unittest.TestCase):
    def test_main_app_starts_without_exception(self):
        app_file = Path(__file__).resolve().parents[1] / "app.py"
        app = AppTest.from_file(str(app_file), default_timeout=120).run()
        self.assertEqual(
            len(app.exception),
            0,
            f"Streamlit raised exceptions: {[x.message for x in app.exception]}",
        )


if __name__ == "__main__":
    unittest.main()
