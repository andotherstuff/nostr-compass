import importlib.util
from pathlib import Path
import unittest


SCRIPT = Path(__file__).parents[1] / "scripts" / "check_newsletter_continuity.py"


def load_module():
    spec = importlib.util.spec_from_file_location("check_newsletter_continuity", SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ContinuityCheckTests(unittest.TestCase):
    def test_inline_project_requires_its_own_primary_source(self):
        checker = load_module()
        previous = "### Wisp\n\nAn older release.\n"
        current = (
            '## Tagged Releases\n\n'
            '<a id="wisp" data-project="Wisp"></a>Wisp gets another mention. '
            '<a id="other" data-project="Other"></a>'
            'Other ships a [release](https://github.com/app/other/releases/tag/v2).'
        )
        self.assertEqual(
            [checker.Finding("Wisp", "no new primary source")],
            checker.review_history(current, [previous]),
        )

    def test_accepts_immutable_gitworkshop_commit_query(self):
        checker = load_module()
        url = "https://gitworkshop.dev/npub1example/relay.ngit.dev/example?commit=" + "a" * 40
        previous = "### Example\n\nAn older release.\n"
        current = f"### Example\n\nNew [source]({url}) changes delivery.\n"
        self.assertEqual([], checker.review_history(current, [previous]))
        self.assertTrue(checker.repeated_sources(current, {url}))

    def test_rejects_unpinned_gitworkshop_queries(self):
        checker = load_module()
        base = "https://gitworkshop.dev/npub1example/relay.ngit.dev/example?commit="
        for value in ("main", "a" * 39, "a" * 41, "g" * 40):
            with self.subTest(value=value):
                self.assertFalse(checker.has_new_primary_source(f"[source]({base}{value})"))

    def test_flags_repeated_project_header_without_new_primary_source(self):
        checker = load_module()
        previous = """### [Nostrord](https://github.com/nostrord/nostrord) v2.2.0\n\n[Release](https://github.com/nostrord/nostrord/releases/tag/v2.2.0) adds direct-message controls.\n"""
        current = """### Nostrord v2.2.0 follow-up\n\nWith [v2.3.0](#nostrord-v230) leading this week's section, this slot only notes that it follows v2.2.0.\n"""

        findings = checker.review(current, previous)

        self.assertEqual(1, len(findings))
        self.assertEqual("Nostrord", findings[0].project)
        self.assertEqual("no new primary source", findings[0].reason)

    def test_allows_repeated_project_with_a_new_primary_source(self):
        checker = load_module()
        previous = """### [Wisp](https://github.com/barrydeen/wisp) v1.1.0\n\n[Release](https://github.com/barrydeen/wisp/releases/tag/v1.1.0) adds relay controls.\n"""
        current = """### Wisp v1.2.0 adds a multi-account switcher\n\n[Wisp](https://github.com/barrydeen/wisp) shipped [v1.2.0](https://github.com/barrydeen/wisp/releases/tag/v1.2.0) with account switching and reply threads.\n"""

        self.assertEqual([], checker.review(current, previous))

    def test_allows_repeated_project_with_a_new_signed_nostr_event(self):
        checker = load_module()
        previous = """### Voca 1.0 reads Nostr events aloud\n\n[Announcement](https://njump.me/naddr1old) describes the release.\n"""
        event = "a7e0f6ff342d8194afd4f6c99316a7f485592c954d39f61cd7a3e5028010c373"
        current = f"""### Voca 1.1.1 keeps signed imports\n\nThe [signed release](https://njump.me/{event}) documents the new failure boundary.\n"""

        self.assertEqual([], checker.review(current, previous))

    def test_accepts_an_exact_nostr_at_event_for_repeat_coverage(self):
        checker = load_module()
        previous = "### Example\n\nEarlier project coverage.\n"
        event = "1f866fa5f2b5fe83ab4e1d46e2153ef4ad598d84afafc1ea7e4b87e6625e9106"
        source = f"https://nostr.at/{event}"
        current = f"### Example\n\n[Signed release]({source}) ships a new build.\n"

        self.assertEqual([], checker.review_history(current, [previous]))
        self.assertTrue(checker.repeated_sources(current, {source}))
        self.assertFalse(checker.has_new_primary_source("[Site](https://nostr.at/)"))

    def test_flags_versioned_project_name_in_previous_heading(self):
        checker = load_module()
        previous = """### [Nostrord v2.2.0](https://github.com/nostrord/nostrord/releases/tag/v2.2.0) adds DM controls\n\nThe [release](https://github.com/nostrord/nostrord/releases/tag/v2.2.0) adds controls.\n"""
        current = """### Nostrord v2.2.0 follow-up\n\nWith [v2.3.0](#nostrord-v230) leading this week's section, this slot only notes that it follows v2.2.0.\n"""

        findings = checker.review(current, previous)

        self.assertEqual([checker.Finding("Nostrord", "no new primary source")], findings)

    def test_flags_versioned_project_name_in_unlinked_previous_heading(self):
        checker = load_module()
        previous = """### Nostrord v2.2.0 adds DM controls\n\n[Release](https://github.com/nostrord/nostrord/releases/tag/v2.2.0) adds controls.\n"""
        current = """### Nostrord v2.2.0 follow-up\n\nWith [v2.3.0](#nostrord-v230) leading this week's section, this slot only notes that it follows v2.2.0.\n"""

        self.assertEqual(
            [checker.Finding("Nostrord", "no new primary source")],
            checker.review(current, previous),
        )

    def test_ignores_projects_absent_from_previous_issue(self):
        checker = load_module()
        previous = "### [Wisp](https://github.com/barrydeen/wisp) v1.1.0\n\nText.\n"
        current = "### ClipRelay ships clipboard sync\n\n[ClipRelay](https://github.com/tajava2006/cliprelay) ships [v0.1.2](https://github.com/tajava2006/cliprelay/releases).\n"

        self.assertEqual([], checker.review(current, previous))

    def test_review_history_catches_repeat_from_older_issue(self):
        checker = load_module()
        older = """### Citrine adds relay management\n\n[Citrine](https://github.com/greenart7c3/Citrine) adds controls.\n"""
        previous = """### A different project\n\n[Release](https://github.com/example/other/releases/tag/v1).\n"""
        current = """### Citrine follow-up\n\nCitrine gets another mention without a release, PR, or commit.\n"""

        findings = checker.review_history(current, [previous, older])

        self.assertIn(checker.Finding("Citrine", "no new primary source"), findings)

    def test_review_history_flags_reused_primary_source_outside_monthly_history(self):
        checker = load_module()
        release = "https://github.com/example/app/releases/tag/v1.2.0"
        older = f"""### Example App 1.2.0\n\n[Release]({release}) shipped.\n"""
        current = f"""### Example App 1.2.0 again\n\n[Release]({release}) shipped.\n"""

        findings = checker.review_history(current, [older])

        self.assertIn(
            checker.Finding(
                release,
                "primary source already covered without a stated status change",
            ),
            findings,
        )

    def test_review_history_catches_reused_protocol_pr_under_generic_heading(self):
        checker = load_module()
        pull = "https://github.com/nostr-protocol/nips/pull/2424"
        older = f"""### Protocol proposals\n\n[NIP PR #2424]({pull}) proposes mutual key declarations.\n"""
        current = f"""### Nostr event formats and discovery\n\n[NIP PR #2424]({pull}) proposes mutual key declarations.\n"""

        findings = checker.review_history(current, [older])

        self.assertIn(
            checker.Finding(
                pull,
                "primary source already covered without a stated status change",
            ),
            findings,
        )

    def test_reuses_primary_sources_only_inside_the_valid_annual_review(self):
        checker = load_module()
        source = "https://github.com/example/app/releases/tag/v1.2.0"
        prior = f"[Release]({source}) shipped."
        frontmatter = "---\ndate: 2026-12-30\n---\n\n"
        annual = f"## Nostr in 2026: Year in review\n\n### Relay adoption\n\n[Release]({source}) became widely used.\n"

        self.assertEqual([], checker.review_history(frontmatter + annual, [prior]))
        weekly = f"## Tagged Releases\n\n### Example App\n\n[Release]({source}) shipped.\n\n"
        self.assertEqual(1, len(checker.review_history(frontmatter + weekly + annual, [prior])))
        wrong_date = frontmatter.replace("12-30", "12-23")
        self.assertEqual(1, len(checker.review_history(wrong_date + annual, [prior])))


    def test_allows_reused_protocol_pr_with_explicit_merge_transition(self):
        checker = load_module()
        pull = "https://github.com/nostr-protocol/nips/pull/2425"
        older = f"""### Protocol proposals\n\n[NIP PR #2425]({pull}) proposes URI handling.\n"""
        current = f"""### Nostr event formats\n\n[NIP PR #2425]({pull}), covered as a proposal last week, has now merged its URI clarification.\n"""

        self.assertEqual([], checker.review_history(current, [older]))

    def test_distinct_forgejo_pulls_keep_their_full_urls(self):
        checker = load_module()
        older_url = "https://git.nostrdev.com/stuff/pakstr/pulls/75"
        current_url = "https://git.nostrdev.com/stuff/pakstr/pulls/105"
        older = f"### Pakstr\n\n[External signing]({older_url}) adds signer handoff.\n"
        current = f"### Pakstr\n\n[Local signing]({current_url}) adds a native signer.\n"

        self.assertEqual({current_url}, checker.primary_urls(current))
        self.assertEqual([], checker.review_history(current, [older]))

    def test_reused_forgejo_pull_still_fails(self):
        checker = load_module()
        url = "https://git.nostrdev.com/stuff/pakstr/pulls/105"
        article = f"### Pakstr\n\n[Local signing]({url}) adds a native signer.\n"

        self.assertIn(
            checker.Finding(url, "primary source already covered without a stated status change"),
            checker.review_history(article, [article]),
        )


if __name__ == "__main__":
    unittest.main()
