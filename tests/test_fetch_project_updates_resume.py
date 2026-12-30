import importlib.util
import asyncio
from pathlib import Path
import unittest
from argparse import Namespace
from datetime import datetime, timezone


SCRIPT = Path(__file__).parents[1] / "scripts" / "fetch_project_updates.py"
SPEC = importlib.util.spec_from_file_location("fetch_project_updates", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class ResumeCheckpointTests(unittest.TestCase):
    def test_completed_repo_keys_includes_no_activity_successes(self):
        existing = {
            "projects": {"active/repo": {"releases": []}},
            "fetched_repos": ["active/repo", "quiet/repo"],
        }
        self.assertEqual(
            MODULE._completed_repo_keys(existing),
            {"active/repo", "quiet/repo"},
        )

    def test_completed_repo_keys_supports_legacy_checkpoints(self):
        existing = {"projects": {"legacy/repo": {"releases": []}}}
        self.assertEqual(MODULE._completed_repo_keys(existing), {"legacy/repo"})

    def test_completed_repo_keys_does_not_infer_failed_repositories(self):
        existing = {
            "projects": {},
            "fetched_repos": ["successful/repo"],
            "errors": ["retry/me"],
        }
        self.assertEqual(
            MODULE._completed_repo_keys(existing), {"successful/repo"}
        )

    def test_completed_resume_does_not_rewrite_immutable_artifact(self):
        self.assertFalse(MODULE._resume_has_collection_work([]))
        self.assertTrue(
            MODULE._resume_has_collection_work([{"owner": "a", "repo": "b"}])
        )


class AbsoluteWindowTests(unittest.TestCase):
    def test_resolves_explicit_absolute_window(self):
        since = MODULE.parse_absolute_time("2026-09-01T16:00:00Z")
        until = MODULE.parse_absolute_time("2026-09-08T16:00:00+00:00")
        self.assertEqual(MODULE.resolve_window(Namespace(since=since, until=until, since_days=None)), (since, until))

    def test_until_filter_is_inclusive_and_preserves_resume_shape(self):
        until = datetime(2026, 9, 8, 16, tzinfo=timezone.utc)
        result = {"releases": [{"published_at": "2026-09-08T16:00:00Z"}, {"published_at": "2026-09-08T16:00:01Z"}], "merged_prs": [], "open_prs": [], "commits": []}
        bounded = MODULE.bound_result_until(result, until)
        self.assertEqual(len(bounded["releases"]), 1)


class ReleaseWindowTests(unittest.TestCase):
    def test_release_collection_reads_past_older_releases_on_each_page(self):
        class Response:
            status_code = 200

            def __init__(self, rows, next_page=None):
                self.rows = rows
                self.headers = {"link": next_page} if next_page else {}

            def json(self):
                return self.rows

        def release(release_id, published_at, *, draft=False):
            return {
                "id": release_id,
                "tag_name": f"v{release_id}",
                "html_url": f"https://github.com/example/repo/releases/tag/v{release_id}",
                "published_at": published_at,
                "prerelease": True,
                "draft": draft,
            }

        class Client:
            def __init__(self):
                self.requested_pages = []

            async def get(self, url):
                self.requested_pages.append(url)
                if len(self.requested_pages) == 1:
                    return Response([
                        release(1, "2026-12-30T10:36:11Z"),
                        release(2, "2026-12-30T14:37:00Z"),
                        release(3, "2026-12-30T14:38:00Z", draft=True),
                    ], "page-two")
                return Response([
                    release(4, "2026-12-29T14:12:00Z"),
                    release(5, "2026-12-30T15:15:00Z"),
                    release(6, "2026-12-30T15:38:14Z"),
                ])

            def _parse_next_link(self, header):
                return header or None

        client = Client()
        releases = asyncio.run(MODULE.fetch_releases(client, "example", "repo", "2026-12-30T14:30:05Z"))
        self.assertEqual(["/repos/example/repo/releases?per_page=100", "page-two"], client.requested_pages)
        self.assertEqual([2, 5, 6], [row["id"] for row in releases])
        bounded = MODULE.bound_result_until(
            {"releases": releases}, datetime(2026, 12, 30, 15, 30, 5, tzinfo=timezone.utc)
        )
        self.assertEqual([2, 5], [row["id"] for row in bounded["releases"]])


class MergedPrEvidenceTests(unittest.TestCase):
    def test_collector_preserves_pr_base_branch_for_editorial_gate(self):
        class Response:
            status_code = 200
            headers = {}

            def json(self):
                return [{
                    "id": 7, "number": 7, "title": "feat: relay health", "body": "",
                    "user": {"login": "alice"}, "merged_at": "2026-09-20T10:00:00Z",
                    "html_url": "https://github.com/example/repo/pull/7", "labels": [],
                    "base": {"ref": "feature"},
                }]

        class Client:
            async def get(self, _url):
                return Response()

            def _parse_next_link(self, _header):
                return None

        rows = asyncio.run(MODULE.fetch_merged_prs(Client(), "example", "repo"))
        self.assertEqual(rows[0]["base_ref"], "feature")


if __name__ == "__main__":
    unittest.main()
