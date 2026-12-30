#!/usr/bin/env python3
"""Manage the real-world-ref-scout reference archive (search, save, tag, rename, GitHub sync)."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

VALID_CATEGORIES = ("vehicles", "architecture", "clothing", "props", "nature", "other")
CONFIG_PATH = Path.home() / ".gemini" / "config" / "real-world-ref-scout.json"


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "untitled"


def parse_csv(value: str | None) -> list[str]:
    if not value:
        return []
    seen: list[str] = []
    for raw in value.split(","):
        item = slugify(raw)
        if item and item not in seen:
            seen.append(item)
    return seen


def resolve_repo_root(explicit_archive_dir: str | None) -> Path:
    if explicit_archive_dir:
        p = Path(explicit_archive_dir).expanduser().resolve()
        return p.parent if p.name == "archive" else p

    env_dir = os.environ.get("REF_ARCHIVE_DIR")
    if env_dir:
        p = Path(env_dir).expanduser().resolve()
        return p.parent if p.name == "archive" else p

    # Resolve symlinks so installed skill symlinks find the cloned repo's archive/
    script_repo = Path(__file__).resolve().parents[3]
    if (script_repo / "archive").is_dir():
        return script_repo

    if CONFIG_PATH.is_file():
        try:
            cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            repo_dir = cfg.get("archive_repo")
            if repo_dir and Path(repo_dir).expanduser().is_dir():
                return Path(repo_dir).expanduser().resolve()
        except Exception:
            pass

    cwd = Path.cwd().resolve()
    if (cwd / "archive").is_dir():
        return cwd

    return script_repo


def load_index(archive_dir: Path) -> dict[str, Any]:
    index_path = archive_dir / "index.json"
    if not index_path.is_file():
        return {"version": 1, "updated_at": "", "entries": []}
    return json.loads(index_path.read_text(encoding="utf-8"))


def save_index(archive_dir: Path, data: dict[str, Any]) -> None:
    data["updated_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    data["entries"] = sorted(data.get("entries", []), key=lambda e: e["id"])
    (archive_dir / "index.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    rebuild_archive_readme(archive_dir, data)


def rebuild_archive_readme(archive_dir: Path, data: dict[str, Any]) -> None:
    lines = [
        "# Reference Archive",
        "",
        "Organized archive of real-world visual references collected by `real-world-ref-scout`.",
        "Always search this archive before performing a new web search.",
        "",
        f"Last updated: `{data.get('updated_at') or 'never'}`  ",
        f"Total archived subjects: **{len(data.get('entries', []))}**",
        "",
        "## Folder & Naming Convention",
        "",
        "- Folder: `archive/<category>/<slug>/`",
        "- Spec sheet: `archive/<category>/<slug>/spec.md`",
        "- Images: `archive/<category>/<slug>/images/<slug>__<angle>__<tags>__<NN>.<ext>`",
        "",
        "## Catalog",
        "",
    ]
    entries = data.get("entries", [])
    if not entries:
        lines.append("_No references archived yet._")
    else:
        lines.extend(
            [
                "| ID | Subject | Tags | Angles | Images | Spec |",
                "| :--- | :--- | :--- | :--- | :---: | :--- |",
            ]
        )
        for entry in entries:
            tags_str = ", ".join(f"`{t}`" for t in entry.get("tags", []))
            angles_str = ", ".join(entry.get("angles", [])) or "—"
            img_count = len(entry.get("images", []))
            rel_spec = entry["spec_path"].removeprefix("archive/")
            lines.append(
                f"| `{entry['id']}` | {entry['subject']} | {tags_str} | {angles_str} | {img_count} | [spec.md](./{rel_spec}) |"
            )
    lines.append("")
    (archive_dir / "README.md").write_text("\n".join(lines), encoding="utf-8")


def cmd_search(args: argparse.Namespace) -> int:
    repo_root = resolve_repo_root(args.archive_dir)
    archive_dir = repo_root / "archive"
    data = load_index(archive_dir)
    query_tokens = [t for t in slugify(args.query).split("-") if t] if args.query else []
    tag_filter = slugify(args.tag) if args.tag else None
    angle_filter = slugify(args.angle) if args.angle else None
    cat_filter = args.category.lower() if args.category else None

    matches: list[tuple[int, dict[str, Any]]] = []
    for entry in data.get("entries", []):
        if cat_filter and entry.get("category") != cat_filter:
            continue
        if tag_filter and tag_filter not in entry.get("tags", []):
            continue
        if angle_filter and angle_filter not in entry.get("angles", []):
            continue

        haystack = " ".join(
            [
                entry.get("id", ""),
                entry.get("subject", ""),
                entry.get("slug", ""),
                " ".join(entry.get("tags", [])),
                " ".join(entry.get("angles", [])),
            ]
        ).lower()

        if not query_tokens:
            score = 1
        else:
            score = sum(1 for tok in query_tokens if tok in haystack)
            if score == 0:
                continue
        matches.append((score, entry))

    matches.sort(key=lambda pair: (-pair[0], pair[1]["id"]))

    if args.json:
        print(json.dumps([m[1] for m in matches], indent=2, ensure_ascii=False))
        return 0

    if not matches:
        print("ARCHIVE MISS: No matching references found.")
        return 1

    print(f"ARCHIVE HIT ({len(matches)} match(es)) in {archive_dir}:")
    for score, entry in matches:
        print(f"- {entry['id']} — {entry['subject']} (score={score})")
        print(f"  tags: {', '.join(entry.get('tags', []))}")
        print(f"  angles: {', '.join(entry.get('angles', [])) or 'none'}")
        print(f"  spec: {repo_root / entry['spec_path']}")
        if entry.get("images"):
            for img in entry["images"]:
                print(f"  image: {repo_root / img}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    repo_root = resolve_repo_root(args.archive_dir)
    archive_dir = repo_root / "archive"
    data = load_index(archive_dir)
    entries = data.get("entries", [])
    if args.category:
        entries = [e for e in entries if e.get("category") == args.category.lower()]
    if args.json:
        print(json.dumps(entries, indent=2, ensure_ascii=False))
        return 0
    if not entries:
        print("Archive is empty.")
        return 0
    for entry in entries:
        print(
            f"{entry['id']} | {entry['subject']} | tags={','.join(entry.get('tags', []))} | images={len(entry.get('images', []))}"
        )
    return 0


def cmd_save(args: argparse.Namespace) -> int:
    repo_root = resolve_repo_root(args.archive_dir)
    archive_dir = repo_root / "archive"
    category = args.category.lower()
    if category not in VALID_CATEGORIES:
        print(f"Error: category must be one of {VALID_CATEGORIES}", file=sys.stderr)
        return 2

    slug = slugify(args.slug or args.subject)
    entry_id = f"{category}/{slug}"
    entry_dir = archive_dir / category / slug
    images_dir = entry_dir / "images"
    entry_dir.mkdir(parents=True, exist_ok=True)
    images_dir.mkdir(parents=True, exist_ok=True)

    data = load_index(archive_dir)
    existing = next((e for e in data["entries"] if e["id"] == entry_id), None)

    tags = parse_csv(args.tags)
    angles = parse_csv(args.angles)
    sources = list(args.source or [])

    if existing:
        for t in existing.get("tags", []):
            if t not in tags:
                tags.append(t)
        for a in existing.get("angles", []):
            if a not in angles:
                angles.append(a)
        for s in existing.get("sources", []):
            if s not in sources:
                sources.append(s)

    saved_images: list[str] = list(existing.get("images", [])) if existing else []
    img_angle = slugify(args.image_angle) if args.image_angle else (angles[0] if angles else "general")
    img_tag_part = "-".join(parse_csv(args.image_tags)[:3] or tags[:3] or ["ref"])

    if args.image:
        if img_angle not in angles:
            angles.append(img_angle)
        existing_nums = len(list(images_dir.glob(f"{slug}__*")))
        for idx, img_path_str in enumerate(args.image, start=existing_nums + 1):
            src = Path(img_path_str).expanduser().resolve()
            if not src.is_file():
                print(f"Warning: image not found, skipping: {src}", file=sys.stderr)
                continue
            ext = src.suffix.lower() or ".jpg"
            dest_name = f"{slug}__{img_angle}__{img_tag_part}__{idx:02d}{ext}"
            dest = images_dir / dest_name
            shutil.copy2(src, dest)
            rel = str(dest.relative_to(repo_root)).replace("\\", "/")
            if rel not in saved_images:
                saved_images.append(rel)

    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    created_at = existing.get("created_at", now_iso) if existing else now_iso

    spec_body = ""
    if args.spec_file:
        spec_body = Path(args.spec_file).expanduser().read_text(encoding="utf-8").strip()
    elif args.spec_text:
        spec_body = args.spec_text.strip()
    elif (entry_dir / "spec.md").is_file():
        spec_body = (entry_dir / "spec.md").read_text(encoding="utf-8").strip()

    # Strip existing frontmatter if re-saving
    if spec_body.startswith("---"):
        parts = spec_body.split("---", 2)
        if len(parts) == 3:
            spec_body = parts[2].strip()

    if not spec_body:
        spec_body = (
            f"# {args.subject}\n\n"
            "## Visual Spec Sheet\n"
            "- **Overall Silhouette & Proportions:**\n"
            "- **Key Structural Parts:**\n"
            "- **Colors & Values:**\n"
            "- **Surface & Materials:**\n"
            "- **Angle & Framing:**\n"
        )

    frontmatter = [
        "---",
        f"id: {entry_id}",
        f"subject: {args.subject}",
        f"category: {category}",
        f"slug: {slug}",
        f"tags: [{', '.join(tags)}]",
        f"angles: [{', '.join(angles)}]",
        f"sources: [{', '.join(sources)}]",
        f"created_at: {created_at}",
        f"updated_at: {now_iso}",
        "---",
        "",
    ]
    spec_path = entry_dir / "spec.md"
    spec_path.write_text("\n".join(frontmatter) + spec_body + "\n", encoding="utf-8")

    entry_record = {
        "id": entry_id,
        "subject": args.subject,
        "category": category,
        "slug": slug,
        "tags": tags,
        "angles": angles,
        "spec_path": f"archive/{category}/{slug}/spec.md",
        "images": saved_images,
        "sources": sources,
        "created_at": created_at,
        "updated_at": now_iso,
    }

    if existing:
        data["entries"] = [entry_record if e["id"] == entry_id else e for e in data["entries"]]
    else:
        data["entries"].append(entry_record)

    save_index(archive_dir, data)
    print(f"Archived reference: {entry_id}")
    print(f"  spec: {spec_path}")
    if saved_images:
        print(f"  images: {len(saved_images)} saved")

    if args.push:
        return git_sync(repo_root, commit_msg=f"archive({category}): save {slug}")
    return 0


def git_sync(repo_root: Path, commit_msg: str | None = None) -> int:
    if not (repo_root / ".git").exists():
        print(f"Error: {repo_root} is not a git repository.", file=sys.stderr)
        return 1

    def run_git(*cmd: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["git", *cmd],
            cwd=str(repo_root),
            text=True,
            capture_output=True,
        )

    remotes = run_git("remote").stdout.strip()
    if commit_msg:
        run_git("add", "archive/")
        diff = run_git("diff", "--cached", "--quiet")
        if diff.returncode != 0:
            res = run_git("commit", "-m", commit_msg)
            if res.returncode != 0:
                print(res.stderr.strip(), file=sys.stderr)
                return res.returncode
            print(f"Committed archive changes: {commit_msg}")

    if not remotes:
        print("No git remote configured yet; changes are saved locally.")
        return 0

    pull = run_git("pull", "--rebase", "--autostash")
    if pull.returncode != 0:
        print(f"Warning: git pull --rebase failed: {pull.stderr.strip()}", file=sys.stderr)

    push = run_git("push")
    if push.returncode != 0:
        print(f"Warning: git push failed: {push.stderr.strip()}", file=sys.stderr)
        return push.returncode
    print("Synced archive with GitHub remote.")
    return 0


def cmd_sync(args: argparse.Namespace) -> int:
    repo_root = resolve_repo_root(args.archive_dir)
    return git_sync(repo_root, commit_msg=args.message)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Search, save, organize, and sync real-world-ref-scout references."
    )
    parser.add_argument("--archive-dir", help="Path to repo root or archive/ directory.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="Search archived references before web search.")
    p_search.add_argument("query", nargs="?", default="", help="Keywords to match.")
    p_search.add_argument("--category", choices=VALID_CATEGORIES)
    p_search.add_argument("--tag", help="Filter by exact tag.")
    p_search.add_argument("--angle", help="Filter by camera angle.")
    p_search.add_argument("--json", action="store_true", help="Output JSON.")
    p_search.set_defaults(func=cmd_search)

    p_list = sub.add_parser("list", help="List all archived references.")
    p_list.add_argument("--category", choices=VALID_CATEGORIES)
    p_list.add_argument("--json", action="store_true", help="Output JSON.")
    p_list.set_defaults(func=cmd_list)

    p_save = sub.add_parser("save", help="Save and organize a newly acquired reference.")
    p_save.add_argument("--category", required=True, choices=VALID_CATEGORIES)
    p_save.add_argument("--subject", required=True, help="Human-readable subject name.")
    p_save.add_argument("--slug", help="Optional custom folder/file slug.")
    p_save.add_argument("--tags", required=True, help="Comma-separated descriptive tags.")
    p_save.add_argument("--angles", help="Comma-separated camera angles (e.g. 3-4-front,side).")
    p_save.add_argument("--spec-file", help="Path to markdown file containing the Visual Spec Sheet.")
    p_save.add_argument("--spec-text", help="Inline markdown for the Visual Spec Sheet.")
    p_save.add_argument("--image", action="append", help="Local reference image path (repeatable).")
    p_save.add_argument("--image-angle", help="Angle label for renamed image files.")
    p_save.add_argument("--image-tags", help="Comma-separated tags for renamed image files.")
    p_save.add_argument("--source", action="append", help="Reference source URL (repeatable).")
    p_save.add_argument("--push", action="store_true", help="Commit and push to GitHub remote.")
    p_save.set_defaults(func=cmd_save)

    p_sync = sub.add_parser("sync", help="Commit (optional) and sync archive with GitHub.")
    p_sync.add_argument("--message", "-m", help="Optional commit message for pending archive edits.")
    p_sync.set_defaults(func=cmd_sync)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
