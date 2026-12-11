#!/usr/bin/env python3
"""
Автоматически обновляет таблицы скиллов в корневом README.md
на основе YAML frontmatter из файлов */SKILL.md.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"

START_EN = "<!-- SKILLS-LIST-EN:START -->"
END_EN = "<!-- SKILLS-LIST-EN:END -->"
START_RU = "<!-- SKILLS-LIST-RU:START -->"
END_RU = "<!-- SKILLS-LIST-RU:END -->"


def parse_frontmatter(skill_md: Path) -> dict[str, str]:
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not match:
        return {}

    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip().strip('"\'')
    return meta


def collect_skills() -> list[dict[str, str]]:
    skills = []
    for skill_dir in sorted(ROOT.iterdir()):
        if not skill_dir.is_dir() or skill_dir.name.startswith("."):
            continue
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            continue

        meta = parse_frontmatter(skill_md)
        name = meta.get("name", skill_dir.name)
        desc_ru = meta.get("description", "Описание не указано")
        desc_en = meta.get("description_en", desc_ru)
        status_en = meta.get("status_en", "Active")
        status_ru = meta.get("status_ru", "Активен")

        refs_dir = skill_dir / "references"
        if refs_dir.is_dir():
            ref_files = sorted(f.name for f in refs_dir.iterdir() if f.is_file())
            refs_str = f"{len(ref_files)} files (`references/`)" if ref_files else "—"
            refs_str_ru = f"{len(ref_files)} файлов (`references/`)" if ref_files else "—"
        else:
            refs_str = "—"
            refs_str_ru = "—"

        skills.append({
            "dir": skill_dir.name,
            "name": name,
            "desc_en": desc_en,
            "desc_ru": desc_ru,
            "refs_en": refs_str,
            "refs_ru": refs_str_ru,
            "status_en": status_en,
            "status_ru": status_ru,
        })
    return skills


def build_table_en(skills: list[dict[str, str]]) -> str:
    lines = [
        "| Skill | Purpose | References | Status |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for s in skills:
        link = f"[`{s['name']}`](./{s['dir']}/)"
        lines.append(f"| {link} | {s['desc_en']} | {s['refs_en']} | {s['status_en']} |")
    return "\n".join(lines)


def build_table_ru(skills: list[dict[str, str]]) -> str:
    lines = [
        "| Скилл | Назначение | Референсы | Статус |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for s in skills:
        link = f"[`{s['name']}`](./{s['dir']}/)"
        lines.append(f"| {link} | {s['desc_ru']} | {s['refs_ru']} | {s['status_ru']} |")
    return "\n".join(lines)


def replace_block(content: str, start_tag: str, end_tag: str, new_body: str) -> str:
    pattern = re.compile(
        rf"({re.escape(start_tag)})\s*.*?\s*({re.escape(end_tag)})",
        re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Маркеры {start_tag} / {end_tag} не найдены в README.md")
    return pattern.sub(rf"\1\n{new_body}\n\2", content)


def main() -> None:
    if not README_PATH.exists():
        raise FileNotFoundError(f"Не найден файл {README_PATH}")

    skills = collect_skills()
    readme_text = README_PATH.read_text(encoding="utf-8")
    readme_text = replace_block(readme_text, START_EN, END_EN, build_table_en(skills))
    readme_text = replace_block(readme_text, START_RU, END_RU, build_table_ru(skills))

    README_PATH.write_text(readme_text, encoding="utf-8")
    print(f"README.md обновлен: найдено скиллов — {len(skills)}")


if __name__ == "__main__":
    main()
