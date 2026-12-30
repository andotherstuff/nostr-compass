from datetime import date
import unittest

from scripts.newsletter_edition import edition_mode, issue_date_from_markdown, review


class NewsletterEditionTests(unittest.TestCase):
    def test_only_final_weekly_edition_of_december_uses_the_new_review(self):
        for day, expected in (
            ("2026-11-25", "monthly-history"),
            ("2026-12-16", "regular"),
            ("2026-12-23", "regular"),
            ("2026-12-30", "year-in-review"),
            ("2027-01-27", "regular"),
            ("2027-03-31", "regular"),
            ("2027-12-29", "year-in-review"),
        ):
            with self.subTest(day=day):
                self.assertEqual(expected, edition_mode(date.fromisoformat(day)))

    def test_annual_review_replaces_deep_dives_and_ends_the_issue(self):
        day = date(2026, 12, 30)
        annual = "## Nostr in 2026: Year in review\n\n### Relay adoption\n\nDiscuss the year's migrations.\n"
        self.assertEqual([], review(annual, day))
        for malformed in (
            "",
            "## Nostr in 2026: Year in review\n",
            "## Nostr in 2026: Year in review\n\n### Relay adoption\n\n---\n\nFooter\n",
            annual.replace("2026", "2025"),
            annual + "\n## Other news\n",
            annual + "\n" + annual,
            "## NIP Deep Dive: NIP-82\n\n" + annual,
        ):
            with self.subTest(markdown=malformed):
                self.assertTrue(review(malformed, day))

    def test_modern_month_end_stops_requesting_monthly_history(self):
        ordinary = date(2027, 1, 27)
        self.assertEqual([], review("## NIP Deep Dive: NIP-82\n", ordinary))
        self.assertTrue(review("## Seven Years of Nostr Januaries\n", ordinary))
        self.assertTrue(review("## Nostr in 2027: Year in review\n", ordinary))

    def test_reads_only_the_frontmatter_date(self):
        self.assertEqual(date(2026, 12, 30), issue_date_from_markdown("---\ndate: 2026-12-30\n---\n"))
        with self.assertRaises(ValueError):
            issue_date_from_markdown("## Body\n\ndate: 2026-12-30\n")
