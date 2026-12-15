import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class ProfileReadmeTests(unittest.TestCase):
    def setUp(self):
        self.en = (ROOT / "README.md").read_text(encoding="utf-8")
        self.fa = (ROOT / "README.fa.md").read_text(encoding="utf-8")

    def test_language_switch_is_bidirectional(self):
        self.assertIn('href="./README.fa.md"', self.en)
        self.assertIn('href="./README.md"', self.fa)

    def test_directions_are_explicit(self):
        self.assertIn('dir="ltr"', self.en)
        self.assertIn('dir="rtl"', self.fa)

    def test_both_languages_cover_the_same_core_sections(self):
        for heading in ("Engineering experience", "Technical toolkit", "Selected projects"):
            self.assertIn(heading, self.en)
        for heading in ("تجربه مهندسی", "جعبه‌ابزار فنی", "پروژه‌های منتخب"):
            self.assertIn(heading, self.fa)

    def test_four_selected_projects_are_linked_in_both_languages(self):
        repos = (
            "imohsenrahmi/mrw",
            "imohsenrahmi/LanEst",
            "imohsenrahmi/m_ai",
            "imohsenrahmi/portfolio",
        )
        for repo in repos:
            self.assertIn(f"https://github.com/{repo}", self.en)
            self.assertIn(f"https://github.com/{repo}", self.fa)

    def test_all_svg_assets_are_valid_xml(self):
        files = list((ROOT / "profile").glob("*.svg"))
        self.assertGreaterEqual(len(files), 6)
        for file in files:
            node = ET.parse(file).getroot()
            self.assertTrue(node.tag.endswith("svg"))
            self.assertIn("viewBox", node.attrib)


    def test_cv_backed_experience_details_are_preserved(self):
        self.assertIn("two systems", self.en)
        self.assertIn("other eleven", self.en)
        self.assertIn("دو سامانه", self.fa)
        self.assertIn("۱۱ سامانه", self.fa)

    def test_brand_concept_image_is_present(self):
        self.assertTrue((ROOT / "profile" / "mr-monogram-concept.png").is_file())


if __name__ == "__main__":
    unittest.main()
