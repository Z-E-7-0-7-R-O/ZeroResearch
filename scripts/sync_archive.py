from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "documents"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- ARCHIVE_START -->"
END_MARKER = "<!-- ARCHIVE_END -->"
MAX_EMBED_BYTES = 450_000  # Keep below GitHub's 512 KB README render ceiling


def parse_doc_metadata(path: Path, text: str) -> tuple[str, str]:
    """Extract ISO date prefix (if present) and primary Markdown heading."""
    stem = path.stem
    date_match = re.match(r"^(\d{4}-\d{2}-\d{2})-(.+)$", stem)
    if date_match:
        date_str = date_match.group(1)
        fallback_title = date_match.group(2).replace("-", " ").title()
    else:
        date_str = ""
        fallback_title = stem.replace("-", " ").replace("_", " ").title()

    title = fallback_title
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            title = stripped[2:].strip()
            break

    return date_str, title


def build_archive_block() -> str:
    if not DOCS_DIR.exists():
        return "*No documents published yet.*"

    md_files = sorted(DOCS_DIR.glob("*.md"), key=lambda p: p.name, reverse=True)
    if not md_files:
        return "*No documents published yet.*"

    blocks: list[str] = []
    used_bytes = 0

    for md_path in md_files:
        raw_text = md_path.read_text(encoding="utf-8").lstrip("\ufeff").strip()
        date_str, title = parse_doc_metadata(md_path, raw_text)
        rel_path = f"./documents/{md_path.name}"

        if date_str:
            summary_html = f"<strong>{date_str}</strong> — {title}"
        else:
            summary_html = f"<strong>{title}</strong>"

        entry_size = len(raw_text.encode("utf-8"))
        if used_bytes + entry_size <= MAX_EMBED_BYTES:
            body = raw_text
            used_bytes += entry_size
        else:
            body = (
                f"*Inline rendering omitted to stay within GitHub's README size limit. "
                f"Open the standalone file directly: [{md_path.name}]({rel_path}).*"
            )

        block = (
            "<details>\n"
            f"<summary>{summary_html}</summary>\n\n"
            f"> **Source File:** [`documents/{md_path.name}`]({rel_path})\n\n"
            f"{body}\n\n"
            "</details>"
        )
        blocks.append(block)

    return "\n\n".join(blocks)


def update_readme() -> None:
    readme_text = README_PATH.read_text(encoding="utf-8")
    if START_MARKER not in readme_text or END_MARKER not in readme_text:
        raise RuntimeError(f"Markers {START_MARKER} / {END_MARKER} not found in README.md")

    archive_content = build_archive_block()
    pattern = re.compile(
        rf"({re.escape(START_MARKER)}).*?({re.escape(END_MARKER)})",
        flags=re.DOTALL,
    )
    updated_text = pattern.sub(
        lambda m: f"{m.group(1)}\n\n{archive_content}\n\n{m.group(2)}",
        readme_text,
        count=1,
    )

    if updated_text != readme_text:
        README_PATH.write_text(updated_text, encoding="utf-8")
        print("README.md Document Archive updated.")
    else:
        print("README.md is already up to date.")


if __name__ == "__main__":
    update_readme()
