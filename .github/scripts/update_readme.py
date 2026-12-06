#!/usr/bin/env python3
"""Auto-update root README.md badges, Progress Tracker, and Repository Structure tree."""

from __future__ import annotations

import datetime
import re
import subprocess
from pathlib import Path
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parents[2]
ROOT_README = REPO_ROOT / "README.md"

ROADMAP_TITLES: dict[str, str] = {
    "01": "LED Blink + Push Button",
    "02": "LDR Night Light",
    "03": "Temperature Display",
    "04": "Ultrasonic Distance Meter",
    "05": "Servo + Potentiometer",
    "06": "Digital Clock",
    "07": "ESP32 Weather Station",
    "08": "Smart Home Relay",
    "09": "Bluetooth / MQTT Logger",
    "10": "FreeRTOS on ESP32",
    "11": "Sensor Fusion + TinyML",
    "12": "Full IoT + Cloud",
}

IGNORED_NAMES = {".git", ".claude", "__pycache__", ".DS_Store", "Thumbs.db"}
CODE_EXTS = {".ino", ".c", ".cpp", ".h", ".hpp", ".py", ".rs", ".js", ".ts"}

WOKWI_URL_RE = re.compile(r"https://wokwi\.com/projects/\d+")
BENCHTW_URL_RE = re.compile(r"https://benchtwin\.com/#view=[A-Za-z0-9_-]+")
TINKERCAD_URL_RE = re.compile(r"https://www\.tinkercad\.com/things/[^\s)>\]\"']+")
PROJECT_DIR_RE = re.compile(r"^(\d{2})-(.+)$")


def encode_rel_path(path: Path) -> str:
    rel = path.relative_to(REPO_ROOT).as_posix()
    return "./" + "/".join(quote(part, safe="-_.~") for part in rel.split("/"))


def git_last_date(rel_path: str) -> str:
    try:
        res = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", rel_path],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        date_str = res.stdout.strip()
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_str):
            return date_str
    except OSError:
        pass
    return ""


def iter_project_files(project_dir: Path) -> list[Path]:
    files: list[Path] = []
    for item in sorted(project_dir.rglob("*")):
        if any(part in IGNORED_NAMES for part in item.parts):
            continue
        if item.is_file():
            files.append(item)
    return files


def extract_title_from_readme(readme_path: Path, fallback: str) -> str:
    try:
        for line in readme_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if line.startswith("# "):
                heading = line[2:].strip()
                heading = re.sub(r"^[^\w]*\d{1,2}\s*[-–—:]\s*", "", heading)
                heading = re.sub(r"^[^\w]*Day\s*\d+\s*[-–—:]\s*", "", heading, flags=re.IGNORECASE)
                return heading.strip() or fallback
    except OSError:
        pass
    return fallback


def analyze_project(num: str, project_dir: Path | None) -> dict[str, str]:
    default_title = ROADMAP_TITLES.get(num, num)
    if project_dir is None or not project_dir.is_dir():
        return {
            "num": num,
            "title": default_title,
            "status": "⬜ Planned",
            "sim": "-",
            "date": "-",
            "done": "false",
        }

    files = iter_project_files(project_dir)
    if not files:
        return {
            "num": num,
            "title": default_title,
            "status": "⬜ Planned",
            "sim": "-",
            "date": "-",
            "done": "false",
        }

    readmes = sorted(
        [f for f in files if f.name.lower() == "readme.md"],
        key=lambda p: (len(p.parts), p.as_posix()),
    )
    primary_readme = readmes[0] if readmes else None

    fallback_title = ROADMAP_TITLES.get(
        num,
        project_dir.name[3:].replace("-", " ").title(),
    )
    title = (
        ROADMAP_TITLES[num]
        if num in ROADMAP_TITLES
        else (
            extract_title_from_readme(primary_readme, fallback_title)
            if primary_readme
            else fallback_title
        )
    )
    link_target = encode_rel_path(primary_readme if primary_readme else project_dir)
    linked_title = f"[{title}]({link_target})"

    has_readme = primary_readme is not None and primary_readme.stat().st_size > 50
    has_code = any(f.suffix.lower() in CODE_EXTS for f in files)

    wokwi_url = ""
    benchtwin_url = ""
    tinkercad_url = ""
    pdf_file: Path | None = None
    diagram_file: Path | None = None
    benchtwin_json: Path | None = None

    for f in files:
        lname = f.name.lower()
        if lname.endswith(".pdf") and pdf_file is None:
            pdf_file = f
        elif lname == "diagram.json" and diagram_file is None:
            diagram_file = f
        elif lname.endswith(".benchtwin.json") and benchtwin_json is None:
            benchtwin_json = f

        if f.suffix.lower() in {".md", ".txt", ".toml"}:
            text = f.read_text(encoding="utf-8", errors="ignore")
            if not wokwi_url:
                m = WOKWI_URL_RE.search(text)
                if m:
                    wokwi_url = m.group(0)
            if not benchtwin_url:
                m = BENCHTW_URL_RE.search(text)
                if m:
                    benchtwin_url = m.group(0)
            if not tinkercad_url:
                m = TINKERCAD_URL_RE.search(text)
                if m:
                    tinkercad_url = m.group(0)

    sim_links: list[str] = []
    if benchtwin_url:
        sim_links.append(f"[BenchTwin]({benchtwin_url})")
    if wokwi_url:
        sim_links.append(f"[Wokwi]({wokwi_url})")
    if tinkercad_url:
        sim_links.append(f"[Tinkercad]({tinkercad_url})")
    if pdf_file is not None:
        sim_links.append(f"[Report]({encode_rel_path(pdf_file)})")
    elif not sim_links and diagram_file is not None:
        sim_links.append(f"[Wokwi JSON]({encode_rel_path(diagram_file)})")
    elif not sim_links and benchtwin_json is not None:
        sim_links.append(f"[BenchTwin JSON]({encode_rel_path(benchtwin_json)})")

    sim_cell = " · ".join(sim_links) if sim_links else "-"

    has_sim = bool(
        wokwi_url
        or benchtwin_url
        or tinkercad_url
        or pdf_file
        or diagram_file
        or benchtwin_json
    )
    is_done = has_readme and has_code and has_sim
    status = "✅ Done" if is_done else "🟡 In Progress"

    commit_date = git_last_date(project_dir.name)
    if not commit_date:
        commit_date = datetime.date.today().isoformat()

    return {
        "num": num,
        "title": linked_title,
        "status": status,
        "sim": sim_cell,
        "date": commit_date,
        "done": "true" if is_done else "false",
    }


def build_tree_lines(directory: Path, prefix: str = "") -> list[str]:
    entries = [
        p
        for p in directory.iterdir()
        if p.name not in IGNORED_NAMES
    ]
    entries.sort(key=lambda p: (not p.is_dir(), p.name.lower()))

    lines: list[str] = []
    for idx, entry in enumerate(entries):
        is_last = idx == len(entries) - 1
        connector = "└── " if is_last else "├── "
        display_name = f"{entry.name}/" if entry.is_dir() else entry.name
        lines.append(f"{prefix}{connector}{display_name}")
        if entry.is_dir():
            extension = "    " if is_last else "│   "
            lines.extend(build_tree_lines(entry, prefix + extension))
    return lines


def replace_section(content: str, tag: str, new_body: str) -> str:
    start_marker = f"<!-- {tag}:START -->"
    end_marker = f"<!-- {tag}:END -->"
    pattern = re.compile(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        re.DOTALL,
    )
    replacement = f"{start_marker}{new_body}{end_marker}"
    if pattern.search(content):
        return pattern.sub(lambda _: replacement, content, count=1)
    raise ValueError(f"Missing markers {start_marker} / {end_marker} in README.md")


PROJECTS_BADGE_RE = re.compile(
    r"!\[Projects\]\(https://img\.shields\.io/badge/Projects-[^)]+\)"
)


def replace_projects_badge(content: str, badge_md: str) -> str:
    if PROJECTS_BADGE_RE.search(content):
        return PROJECTS_BADGE_RE.sub(lambda _: badge_md, content, count=1)
    raise ValueError("Missing Projects badge in README.md")


def main() -> None:
    discovered: dict[str, Path] = {}
    for entry in sorted(REPO_ROOT.iterdir()):
        if entry.is_dir():
            m = PROJECT_DIR_RE.match(entry.name)
            if m:
                discovered[m.group(1)] = entry

    all_nums = sorted(set(ROADMAP_TITLES.keys()) | set(discovered.keys()), key=int)
    rows = [analyze_project(num, discovered.get(num)) for num in all_nums]

    done_count = sum(1 for r in rows if r["done"] == "true")
    total_count = len(rows)

    badge_md = (
        f"![Projects](https://img.shields.io/badge/Projects-"
        f"{done_count}%2F{total_count}-orange)"
    )

    table_lines = [
        "| # | Project | Status | Simulation | Date |",
        "|---|---------|--------|------------|------|",
    ]
    for r in rows:
        table_lines.append(
            f"| {r['num']} | {r['title']} | {r['status']} | {r['sim']} | {r['date']} |"
        )
    progress_md = "\n" + "\n".join(table_lines) + "\n"

    tree_lines = [f"{REPO_ROOT.name}/"] + build_tree_lines(REPO_ROOT)
    tree_md = "\n```text\n" + "\n".join(tree_lines) + "\n```\n"

    content = ROOT_README.read_text(encoding="utf-8")
    updated = replace_projects_badge(content, badge_md)
    updated = replace_section(updated, "AUTO-PROGRESS", progress_md)
    updated = replace_section(updated, "AUTO-TREE", tree_md)

    if updated != content:
        ROOT_README.write_text(updated, encoding="utf-8", newline="\n")
        print(f"Updated README.md ({done_count}/{total_count} projects done).")
    else:
        print("README.md is already up to date.")


if __name__ == "__main__":
    main()
