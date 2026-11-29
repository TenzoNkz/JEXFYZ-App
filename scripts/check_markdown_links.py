#!/usr/bin/env python3
"""Validate repository-local Markdown links and heading fragments."""

from __future__ import annotations

import argparse
import html
import posixpath
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

MARKDOWN_SUFFIXES = {".md", ".markdown"}
FENCE_OPEN_RE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
ATX_HEADING_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+|$)(.*?)[ \t]*#*[ \t]*$")
SETEXT_RE = re.compile(r"^ {0,3}(=+|-+)[ \t]*$")
REFERENCE_DEFINITION_RE = re.compile(
    r"^ {0,3}\[([^\]]+)\]:[ \t]*(?:<([^>\n]+)>|([^\s]+))", re.MULTILINE
)
INLINE_LINK_RE = re.compile(
    r"!?\[(?P<label>[^\]]*)\]\([ \t]*"
    r"(?:<(?P<angle>(?:\\.|[^>\n])*)>|(?P<bare>(?:\\.|[^()\s]|\([^()\s]*\))+))"
    r"(?:[ \t]+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?[ \t]*\)"
)
REFERENCE_USE_RE = re.compile(r"!?\[([^\]]+)\](?:\[([^\]]*)\])?")
INLINE_CODE_RE = re.compile(r"(?<!\x60) (\x60+)(?!\x60).*?(?<!\x60)\1(?!\x60)", re.DOTALL | re.VERBOSE)
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
HTML_TAG_RE = re.compile(r"<[^>]+>")
INLINE_LINK_TEXT_RE = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
BACKSLASH_ESCAPE_RE = re.compile(r"\\([!\"#$%&'()*+,\-./:;<=>?@\[\\\]^_\x60{|}~])")


@dataclass(frozen=True, order=True)
class LinkReference:
    source: str
    line: int
    destination: str


@dataclass(frozen=True, order=True)
class LinkIssue:
    source: str
    line: int
    destination: str
    reason: str

    def format(self) -> str:
        return f"{self.source}:{self.line}: {self.destination!r}: {self.reason}"


def _remove_fenced_code(text: str) -> str:
    """Remove fenced code blocks while preserving line numbers."""
    output: list[str] = []
    fence_character: str | None = None
    fence_length = 0

    for line in text.splitlines(keepends=True):
        match = FENCE_OPEN_RE.match(line.rstrip("\r\n"))
        if fence_character is None:
            if match:
                marker = match.group(1)
                fence_character = marker[0]
                fence_length = len(marker)
                output.append("\n" if line.endswith(("\n", "\r")) else "")
            else:
                output.append(line)
            continue

        closing = re.match(r"^ {0,3}(\x60+|~+)[ \t]*$", line.rstrip("\r\n"))
        if (
            closing
            and closing.group(1)[0] == fence_character
            and len(closing.group(1)) >= fence_length
        ):
            fence_character = None
            fence_length = 0
        output.append("\n" if line.endswith(("\n", "\r")) else "")

    return "".join(output)


def _remove_inline_code_and_comments(text: str) -> str:
    """Mask inline code and HTML comments without shifting source lines."""
    text = HTML_COMMENT_RE.sub(lambda match: "\n" * match.group(0).count("\n"), text)
    return INLINE_CODE_RE.sub(lambda match: " " * len(match.group(0)), text)


def _normalize_reference_label(label: str) -> str:
    return " ".join(label.split()).casefold()


def _unescape_destination(destination: str) -> str:
    return html.unescape(BACKSLASH_ESCAPE_RE.sub(r"\1", destination.strip()))


def extract_links(source_path: str, text: str) -> list[LinkReference]:
    """Extract inline, image, full/collapsed/shortcut reference links."""
    text = _remove_inline_code_and_comments(_remove_fenced_code(text))
    definitions: dict[str, str] = {}
    definition_spans: list[tuple[int, int]] = []

    for match in REFERENCE_DEFINITION_RE.finditer(text):
        destination = match.group(2) if match.group(2) is not None else match.group(3)
        if destination:
            definitions[_normalize_reference_label(match.group(1))] = _unescape_destination(
                destination
            )
        definition_spans.append(match.span())

    masked = list(text)
    for start, end in definition_spans:
        for index in range(start, end):
            if masked[index] != "\n":
                masked[index] = " "
    working = "".join(masked)
    links: list[LinkReference] = []

    for match in INLINE_LINK_RE.finditer(working):
        destination = match.group("angle") or match.group("bare")
        label = match.group("label")
        prefix = working[max(0, match.start() - 32) : match.start()]
        is_flutter_keyed_text_notation = (
            label.startswith("<'")
            and label.endswith("'>")
            and re.search(r"\bText-$", prefix) is not None
        )
        # APP_BUILD_REPORT records Flutter's Text-[<'key'>]('value') debug
        # notation. Its brackets are not Markdown link delimiters and must not
        # be interpreted as a repository path or anchor.
        if destination and not is_flutter_keyed_text_notation:
            line = working.count("\n", 0, match.start()) + 1
            links.append(
                LinkReference(source_path, line, _unescape_destination(destination))
            )
        for index in range(match.start(), match.end()):
            if masked[index] != "\n":
                masked[index] = " "
    working = "".join(masked)

    for match in REFERENCE_USE_RE.finditer(working):
        label = match.group(2) if match.group(2) else match.group(1)
        destination = definitions.get(_normalize_reference_label(label))
        if destination:
            line = working.count("\n", 0, match.start()) + 1
            links.append(LinkReference(source_path, line, destination))

    return sorted(set(links))


def _plain_heading_text(heading: str) -> str:
    heading = INLINE_LINK_TEXT_RE.sub(r"\1", heading)
    heading = HTML_TAG_RE.sub("", heading)
    heading = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = re.sub(r"[\x60*_~]", "", heading)
    return heading.strip()


def github_heading_slug(heading: str) -> str:
    """Create the GitHub-style fragment slug used for Markdown headings."""
    heading = _plain_heading_text(heading).casefold()
    heading = re.sub(r"[^\w\- ]", "", heading, flags=re.UNICODE)
    return re.sub(r"\s+", "-", heading).strip("-")


def extract_heading_slugs(text: str) -> set[str]:
    """Extract ATX/setext heading slugs, including GitHub duplicate suffixes."""
    text = _remove_inline_code_and_comments(_remove_fenced_code(text))
    lines = text.splitlines()
    slugs: set[str] = set()

    def add_heading(raw: str) -> None:
        base = github_heading_slug(raw)
        if not base:
            return
        slug = base
        suffix = 0
        while slug in slugs:
            suffix += 1
            slug = f"{base}-{suffix}"
        slugs.add(slug)

    for index, line in enumerate(lines):
        atx = ATX_HEADING_RE.match(line)
        if atx:
            add_heading(atx.group(2))
            continue
        setext = SETEXT_RE.match(line)
        if setext and index > 0:
            previous = lines[index - 1].strip()
            if previous and not previous.startswith(("#", ">", "-", "*", "+")):
                add_heading(previous)

    return slugs


def _tracked_files(root: Path) -> list[str]:
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=root,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except FileNotFoundError as error:
        raise RuntimeError("git is required to enumerate tracked repository files") from error
    except subprocess.CalledProcessError as error:
        detail = error.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"git ls-files failed: {detail or error.returncode}") from error

    return sorted(
        path
        for path in result.stdout.decode("utf-8", errors="surrogateescape").split("\0")
        if path
    )


def _tracked_markdown_files(root: Path) -> list[str]:
    return [
        path
        for path in _tracked_files(root)
        if Path(path).suffix.casefold() in MARKDOWN_SUFFIXES
    ]


def _resolve_repository_path(source: str, destination: str) -> str | None:
    parsed = urlsplit(destination)
    if parsed.scheme or parsed.netloc:
        return None
    if destination.startswith("//"):
        return None

    target = unquote(parsed.path)
    if not target:
        target = source
    target = _unescape_destination(target)
    if target.startswith("/"):
        normalized = posixpath.normpath(target.lstrip("/"))
    else:
        normalized = posixpath.normpath(posixpath.join(posixpath.dirname(source), target))
    return normalized


def check_repository(root: Path) -> tuple[list[str], list[LinkIssue]]:
    """Check every tracked Markdown file against tracked local targets."""
    root = root.resolve()
    tracked_paths = _tracked_files(root)
    markdown_files = [
        path for path in tracked_paths if Path(path).suffix.casefold() in MARKDOWN_SUFFIXES
    ]
    tracked_files = set(tracked_paths)
    directory_prefixes = {posixpath.dirname(path) for path in tracked_files}
    directory_prefixes.update(
        "/".join(path.split("/")[:index])
        for path in tracked_files
        for index in range(1, len(path.split("/")))
    )

    contents: dict[str, str] = {}
    for relative in markdown_files:
        file_path = (root / relative).resolve()
        if not file_path.is_relative_to(root):
            continue
        contents[relative] = file_path.read_text(encoding="utf-8")

    headings = {path: extract_heading_slugs(text) for path, text in contents.items()}
    issues: list[LinkIssue] = []

    for source in markdown_files:
        source_text = contents.get(source)
        if source_text is None:
            continue
        for link in extract_links(source, source_text):
            destination = link.destination
            parsed = urlsplit(destination)
            target_path = _resolve_repository_path(source, destination)
            if target_path is None:
                continue

            fragment = unquote(parsed.fragment)
            if target_path == ".." or target_path.startswith("../"):
                issues.append(
                    LinkIssue(source, link.line, destination, "target escapes the repository root")
                )
                continue

            is_directory = target_path in directory_prefixes or destination.endswith("/")
            if is_directory:
                candidates = [
                    posixpath.join(target_path, "README.md"),
                    posixpath.join(target_path, "index.md"),
                ]
                markdown_target = next((item for item in candidates if item in contents), None)
                if fragment and markdown_target is None:
                    issues.append(
                        LinkIssue(
                            source,
                            link.line,
                            destination,
                            "directory fragment cannot be checked without README.md or index.md",
                        )
                    )
                elif fragment and github_heading_slug(fragment) not in headings.get(
                    markdown_target or "", set()
                ):
                    issues.append(
                        LinkIssue(
                            source,
                            link.line,
                            destination,
                            f"heading fragment not found in {markdown_target}",
                        )
                    )
                continue

            if target_path not in tracked_files:
                issues.append(LinkIssue(source, link.line, destination, "target is not tracked"))
                continue

            if fragment and Path(target_path).suffix.casefold() in MARKDOWN_SUFFIXES:
                target_headings = headings.get(target_path)
                if target_headings is None:
                    target_text = (root / target_path).read_text(encoding="utf-8")
                    target_headings = extract_heading_slugs(target_text)
                    headings[target_path] = target_headings
                fragment_slug = github_heading_slug(fragment)
                if fragment_slug not in target_headings:
                    issues.append(
                        LinkIssue(
                            source,
                            link.line,
                            destination,
                            f"heading fragment not found in {target_path}",
                        )
                    )

    return markdown_files, sorted(set(issues))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="repository root (defaults to the current working directory)",
    )
    args = parser.parse_args(argv)

    try:
        markdown_files, issues = check_repository(args.root)
    except (OSError, RuntimeError, UnicodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    if issues:
        print("Broken repository-local Markdown links:", file=sys.stderr)
        for issue in issues:
            print(f"- {issue.format()}", file=sys.stderr)
        print(
            f"Found {len(issues)} issue(s) across {len(markdown_files)} tracked Markdown file(s).",
            file=sys.stderr,
        )
        return 1

    print(
        f"Checked {len(markdown_files)} tracked Markdown file(s); "
        "no broken local links or heading fragments found."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
