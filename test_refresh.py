import unittest
from refresh import clean, section, normalize


class Records(unittest.TestCase):
    row = dict(html_url="https://github.com/team/sdk/pull/12", title="Fix | retry",
               state="closed", created_at="2026-12-10T12:00:00Z",
               user={"login":"saadtsx"}, pull_request={"merged_at":None})

    def test_closed_is_not_merged(self):
        self.assertEqual(normalize([self.row])[0]["state"], "closed")
        merged = dict(self.row, pull_request={"merged_at":"2026-12-14"})
        self.assertEqual(normalize([merged])[0]["state"], "merged")

    def test_reject_unusable_response(self):
        for items in [[], [dict(self.row, draft=True)], [dict(self.row, user={"login":"other"})]]:
            with self.assertRaises(RuntimeError):
                normalize(items)
        with self.assertRaises(ValueError):
            normalize([dict(self.row, html_url="https://other.invalid")])

    def test_safe_table(self):
        self.assertEqual(len(normalize([self.row, self.row])), 1)
        self.assertIn(clean(self.row["title"]), section(normalize([self.row])))
        self.assertNotIn("<", clean("<br>"))
