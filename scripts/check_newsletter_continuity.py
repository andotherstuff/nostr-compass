#!/usr/bin/env python3
"""Flag repeated newsletter coverage that lacks a new primary source.

This is an editorial gate, not a prose scorer. A project repeated from the
prior issue must cite a new release, pull request, commit, or other primary
source in its own section. Reusing the same primary-source URL anywhere in
the issue is also a blocking duplicate, including protocol items under generic
family headings. Reuse is allowed only when the paragraph explicitly states a
material status transition, such as an open proposal that has now merged.
The separately checked annual review may cite the original sources again.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import namedtuple
from html import unescape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from newsletter_edition import weekly_copy
from project_story_anchors import PROJECT_STORY_ANCHOR

Finding = namedtuple("Finding", "project reason")

ENTRY_RE = re.compile(r"^###\s+(?P<heading>.+)$|" + PROJECT_STORY_ANCHOR, re.MULTILINE)
LINK_LABEL_RE = re.compile(r"\[([^\]]+)\]\([^\)]+\)")
PRIMARY_URL_RE = re.compile(
    r"(?:https?://[^\s)]+/(?:releases(?:/tag)?|pulls?|commit|merge_requests|-/commit)(?:/[^\s)]*)?"
    r"|https?://gitworkshop\.dev/[^\s)?]+\?commit=[0-9a-f]{40}(?=[&#\s)]|$)"
    r"|https?://primal\.net/e/[0-9a-f]+"
    r"|https?://(?:www\.)?(?:njump\.me|nostr\.at)/(?:[0-9a-f]{64}|n(?:event|addr)1[0-9a-z]+))"
)
STATUS_TRANSITION_RE = re.compile(
    r"\b(?:covered|reported|described|introduced|proposed)\b.{0,100}"
    r"\b(?:previously|last week|last issue|in the [A-Z][a-z]+ \d{1,2} issue)\b.{0,160}"
    r"\b(?:has now|now|since)\b.{0,80}\b(?:merged|closed|released|shipped|adopted)\b",
    re.IGNORECASE | re.DOTALL,
)


def sections(markdown: str) -> list[tuple[str, str]]:
    """Return each heading or inline project label with its own supporting text."""
    headings = list(ENTRY_RE.finditer(markdown))
    result = []
    for index, match in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(markdown)
        body = markdown[match.end() : end]
        body = body.split("\n## ", 1)[0]
        result.append((match["heading"] or unescape(match["story_label"]), body))
    return result


def canonical_project_name(label: str) -> str:
    """Remove a trailing version or editorial action phrase from a heading label."""
    boundary = re.match(
        r"^(.*?)(?:(?:\s+v?\d+\.\d+(?:\.\d+)?(?:[-.][A-Za-z0-9]+)?)\b|"
        r"\s+(?:adds|brings|builds|cuts|fixes|gets|keeps|lands|launches|moves|opens|"
        r"pairs|recovers|rewrites|ships|tightens|turns|updates|widens)\b)",
        label,
        re.IGNORECASE,
    )
    return (boundary.group(1) if boundary else label).strip()


def heading_project(heading: str, known_projects: set[str] | None = None) -> str | None:
    """Extract a project label from a linked heading or a known-project prefix."""
    linked = LINK_LABEL_RE.match(heading.lstrip())
    if linked:
        return canonical_project_name(linked.group(1).strip())
    if known_projects:
        heading_folded = heading.casefold()
        matches = [project for project in known_projects
                   if heading_folded.startswith(project.casefold())
                   and (len(heading_folded) == len(project)
                        or not heading_folded[len(project)].isalnum())]
        if matches:
            return max(matches, key=len)
    return canonical_project_name(heading)


def has_new_primary_source(body: str) -> bool:
    """A repeated item needs a directly linked release, PR, or commit."""
    return bool(PRIMARY_URL_RE.search(body))


def review(current: str, previous: str) -> list[Finding]:
    previous_projects = {
        project
        for heading, _ in sections(previous)
        if (project := heading_project(heading)) is not None
    }
    findings = []
    for heading, body in sections(weekly_copy(current)):
        project = heading_project(heading, previous_projects)
        if project and project in previous_projects and not has_new_primary_source(body):
            findings.append(Finding(project, "no new primary source"))
    return findings


def primary_urls(markdown: str) -> set[str]:
    return {url.rstrip(".,") for url in PRIMARY_URL_RE.findall(markdown)}


def paragraphs(markdown: str) -> list[str]:
    """Return blocks so any status-transition exemption remains local."""
    blocks = []
    for paragraph in re.split(r"\n\s*\n", markdown):
        start = 0
        for anchor in re.finditer(PROJECT_STORY_ANCHOR, paragraph):
            blocks.append(paragraph[start:anchor.start()])
            start = anchor.end()
        blocks.append(paragraph[start:])
    return [block.strip() for block in blocks if block.strip()]


def repeated_sources(current: str, previous_sources: set[str]) -> list[Finding]:
    """Catch reused primary URLs even below generic protocol headings."""
    findings: list[Finding] = []
    for paragraph in paragraphs(current):
        reused = primary_urls(paragraph) & previous_sources
        if not reused or STATUS_TRANSITION_RE.search(paragraph):
            continue
        for url in sorted(reused):
            findings.append(
                Finding(url, "primary source already covered without a stated status change")
            )
    return findings


def review_history(current: str, previous_issues: list[str]) -> list[Finding]:
    """Review against all earlier issues, not only the immediately prior one."""
    current = weekly_copy(current)
    previous_projects: set[str] = set()
    previous_sources: set[str] = set()
    for previous in previous_issues:
        previous_projects.update(
            project
            for heading, _ in sections(previous)
            if (project := heading_project(heading)) is not None
        )
        previous_sources.update(primary_urls(previous))

    findings: list[Finding] = repeated_sources(current, previous_sources)
    for heading, body in sections(current):
        project = heading_project(heading, previous_projects)
        if not project or project not in previous_projects:
            continue
        current_sources = primary_urls(f"{heading}\n{body}")
        if not current_sources:
            findings.append(Finding(project, "no new primary source"))
            continue
        # Exact URL reuse is handled globally above, including protocol-family
        # sections whose headings are not project names.
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current", type=Path)
    parser.add_argument("previous", type=Path, nargs="*")
    parser.add_argument(
        "--history-dir",
        type=Path,
        help="compare with every earlier *-newsletter.md in this directory",
    )
    args = parser.parse_args()

    previous_paths = list(args.previous)
    if args.history_dir:
        previous_paths.extend(
            path
            for path in sorted(args.history_dir.glob("*-newsletter.md"))
            if path.resolve() != args.current.resolve() and path.name < args.current.name
        )
    if not previous_paths:
        parser.error("provide a previous issue or --history-dir")
    previous_text = [path.read_text() for path in dict.fromkeys(previous_paths)]
    findings = (
        review(args.current.read_text(), previous_text[0])
        if len(previous_text) == 1
        else review_history(args.current.read_text(), previous_text)
    )
    if not findings:
        print("PASS: repeated topics use new sources or state a material status change")
        return 0

    for finding in findings:
        print(f"FAIL: {finding.project}: {finding.reason}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
