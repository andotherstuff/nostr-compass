import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class Nip34CollectionTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("jq"), "the NIP-34 collector requires jq")
    def test_receipt_keeps_native_repo_coordinates_and_tracked_activity(self):
        tracked = "a" * 64
        new_author = "b" * 64
        other_author = "c" * 64

        def announcement(event_id, author, created_at):
            return {
                "id": event_id, "pubkey": author, "created_at": created_at,
                "kind": 30617, "content": "", "tags": [
                    ["d", "shared"], ["name", "Shared"],
                    ["clone", f"https://example.test/{author}/shared.git"],
                ],
            }

        start = 1794672000
        known = announcement("1" * 64, tracked, start + 10)
        older = announcement("2" * 64, new_author, start + 20)
        newer = announcement("3" * 64, new_author, start + 30)
        other = announcement("4" * 64, other_author, start + 40)
        patch = {"id": "5" * 64, "pubkey": tracked, "created_at": start + 50, "kind": 1617, "tags": [], "content": ""}
        issue = {"id": "6" * 64, "pubkey": tracked, "created_at": start + 60, "kind": 1621, "tags": [], "content": "Issue"}

        with TemporaryDirectory() as directory:
            repo = Path(directory)
            scripts = repo / "scripts"
            scripts.mkdir()
            for name in ("fetch_nip34_repos.sh", "nostr_common.sh", "source_collector_receipt.py"):
                shutil.copyfile(SCRIPTS / name, scripts / name)
            data = repo / "data"
            data.mkdir()
            (data / "nip34_tracked.yml").write_text(
                f"tracked_repos:\n  - name: Known Shared\n    d_tag: shared\n    pubkey: {tracked}\n"
            )
            bin_dir = repo / "bin"
            bin_dir.mkdir()
            nak = bin_dir / "nak"
            nak.write_text(
                "#!/usr/bin/env python3\nimport json, sys\n"
                "args = sys.argv[1:]\nkind = args[args.index('-k') + 1]\n"
                f"events = {{'30617': {repr([known, older, newer, other])}, '1617': {repr([patch])}, '1621': {repr([issue])}}}[kind]\n"
                "for event in events:\n"
                "    if '-a' not in args or event['pubkey'] == args[args.index('-a') + 1]:\n"
                "        print(json.dumps(event))\n"
            )
            nak.chmod(0o700)
            # The common script prepends installed tool directories to PATH.
            # Keep every relay query behind the fixture even when nak is installed there.
            timeout = bin_dir / "timeout"
            timeout.write_text(f'#!/bin/bash\nshift 2\nexec "{nak}" "$@"\n')
            timeout.chmod(0o700)
            env = dict(os.environ, PATH=f"{bin_dir}:{os.environ['PATH']}",
                       COMPASS_SOURCE_PASS_ID="test-native-activity",
                       COMPASS_WINDOW_SINCE="2026-11-14T16:00:00Z",
                       COMPASS_WINDOW_UNTIL="2026-11-15T16:00:00Z")
            result = subprocess.run(["bash", str(scripts / "fetch_nip34_repos.sh")],
                                    env=env, capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr)
            artifact = json.loads(next((data / "nip34_repos").glob("nip34_*.json")).read_text())
            receipt = json.loads((data / "source_runs/collector_test-native-activity_nip34.json").read_text())

        self.assertEqual({row["event_id"] for row in artifact["discovered"]}, {newer["id"], other["id"]})
        expected = {event["id"]: decision for decision, events in (
            ("include", [newer, other, patch, issue]), ("skip", [known, older])
        ) for event in events}
        self.assertEqual({key: value["decision"] for key, value in receipt["dispositions"].items()}, expected)


if __name__ == "__main__":
    unittest.main()
