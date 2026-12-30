#!/usr/bin/env python3
"""Classify a planned Compass edition and validate its retrospective section."""

from __future__ import annotations

import argparse
from datetime import date, timedelta
from pathlib import Path
import re


ANNUAL_POLICY_START = date(2026, 12, 16)
ANNUAL_HEADING = re.compile(r"Nostr in \d{4}: Year in review")
MONTHLY_HEADING = re.compile(r"(?:December Recap: )?\w+ Years of Nostr \w+")
H2 = re.compile(r"(?m)^##[ \t]+(.+?)[ \t]*$")


def edition_mode(issue_date: date) -> str:
    next_issue = issue_date + timedelta(days=7)
    if issue_date < ANNUAL_POLICY_START:
        return "monthly-history" if next_issue.month != issue_date.month else "regular"
    return "year-in-review" if next_issue.year != issue_date.year else "regular"


def year_in_review_heading(heading: str) -> bool:
    return ANNUAL_HEADING.fullmatch(heading) is not None


def issue_date_from_markdown(markdown: str) -> date:
    frontmatter = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*$", markdown, re.MULTILINE | re.DOTALL)
    if frontmatter:
        match = re.search(r"(?m)^date:[ \t]*(\d{4}-\d{2}-\d{2})[ \t]*$", frontmatter[1])
        if match:
            return date.fromisoformat(match[1])
    raise ValueError("newsletter frontmatter has no ISO date")


def review(markdown: str, issue_date: date) -> list[str]:
    if issue_date < ANNUAL_POLICY_START:
        return []

    headings = list(H2.finditer(markdown))
    annual = [heading for heading in headings if year_in_review_heading(heading[1])]
    problems = []
    if any(MONTHLY_HEADING.fullmatch(heading[1]) for heading in headings):
        problems.append("monthly history sections are retired")

    if edition_mode(issue_date) != "year-in-review":
        if annual:
            problems.append("the year in review belongs in the final weekly issue of December")
        return problems

    title = f"Nostr in {issue_date.year}: Year in review"
    if len(annual) != 1 or annual[0][1] != title or annual[0] != headings[-1]:
        problems.append(f"the issue must end with one ## {title} section")
    elif not re.search(
        r"(?m)^###[ \t]+[^\n]+\n(?:[ \t]*\n)*[ \t]*(?![#>]|[-*+][ \t])\S",
        markdown[annual[0].end():].split("\n---\n", 1)[0],
    ):
        problems.append("the year in review needs a substantive subsection")
    if any(heading[1].startswith("NIP Deep Dive") for heading in headings):
        problems.append("the year in review replaces the NIP deep dives")
    return problems


def weekly_copy(markdown: str) -> str:
    """Keep the continuity gate on weekly news when a valid annual section follows it."""
    try:
        issue_date = issue_date_from_markdown(markdown)
    except ValueError:
        return markdown
    if edition_mode(issue_date) == "year-in-review" and not review(markdown, issue_date):
        annual = next(heading for heading in H2.finditer(markdown) if year_in_review_heading(heading[1]))
        return markdown[:annual.start()]
    return markdown


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--date", type=date.fromisoformat)
    source.add_argument("--draft", type=Path)
    parser.add_argument("--mode", choices=("regular", "monthly-history", "year-in-review"))
    args = parser.parse_args()
    if args.date:
        print(edition_mode(args.date))
        return 0

    markdown = args.draft.read_text()
    try:
        issue_date = issue_date_from_markdown(markdown)
    except ValueError as exc:
        parser.error(str(exc))
    if args.draft.name.endswith("-newsletter.md") and args.draft.name != f"{issue_date}-newsletter.md":
        parser.error("newsletter date differs from its canonical filename")

    mode = edition_mode(issue_date)
    problems = review(markdown, issue_date)
    if args.mode and args.mode != mode and (issue_date >= ANNUAL_POLICY_START or args.mode == "year-in-review"):
        problems.append(f"the editorial receipt must use {mode} mode")
    if problems:
        print("\n".join(problems))
        return 1
    print(f"PASS: {issue_date} uses {mode} edition policy")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
