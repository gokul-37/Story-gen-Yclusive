"""Validate the Yclusive text-only comic story dataset."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED = {
    "age_3_5": {
        "age_group": "3-5",
        "files": {
            "animal_pets.json": "Animal & Pets",
            "good_habits.json": "Good Habits",
            "kindness.json": "Kindness",
            "faith.json": "Faith",
            "friendship.json": "Friendship",
            "honesty.json": "Honesty",
        },
    },
    "age_6_10": {
        "age_group": "6-10",
        "files": {
            "animal_adventures.json": "Animal Adventures",
            "fantasy.json": "Fantasy",
            "superhero.json": "Superhero",
            "historical_adventure.json": "Historical Adventure",
            "inspirational.json": "Inspirational",
            "science_fiction.json": "Science Fiction",
        },
    },
    "age_11_15": {
        "age_group": "11-15",
        "files": {
            "friendship.json": "Friendship",
            "mystery_thriller.json": "Mystery & Thriller",
            "sports.json": "Sports",
            "ancient_myths.json": "Ancient Myths",
            "epic_adventures.json": "Epic Adventures",
            "legendary_heroes.json": "Legendary Heroes",
        },
    },
}
WRAPPER_KEYS = {"age_group", "genre", "stories"}
STORY_KEYS = {"story_id", "title", "age_group", "genre", "description", "characters", "moral", "pages"}
CHARACTER_KEYS = {"name", "role", "description"}
PAGE_KEYS = {"page_number", "page_title", "panels"}
PANEL_KEYS = {"panel_number", "scene_description", "narration", "dialogue"}
DIALOGUE_KEYS = {"character", "text"}
PLACEHOLDER_MARKERS = (
    "placeholder",
    "write the actual",
    "continue the story",
    "describe the next",
    "narration goes here",
    "todo",
    "lorem ipsum",
    "tbd",
)
MIN_NARRATION_WORDS = {"3-5": 15, "6-10": 25, "11-15": 26}
MIN_SCENE_WORDS = 10


def validate() -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    ids: list[str] = []
    titles: list[str] = []
    all_stories: list[dict] = []
    by_id: dict[str, dict] = {}
    story_file_by_id: dict[str, str] = {}
    total_files = 0
    total_pages = 0
    total_panels = 0

    dataset_dir = ROOT / "dataset"
    actual_folders = {p.name for p in dataset_dir.iterdir() if p.is_dir()} if dataset_dir.is_dir() else set()
    expected_folders = set(EXPECTED.keys())
    if actual_folders != expected_folders:
        extras = actual_folders - expected_folders
        missing = expected_folders - actual_folders
        if extras:
            errors.append(f"Unexpected age-group folders in dataset/: {', '.join(sorted(extras))}")
        if missing:
            errors.append(f"Missing age-group folders in dataset/: {', '.join(sorted(missing))}")

    for folder, spec in EXPECTED.items():
        expected_age = spec["age_group"]
        files_map = spec["files"]
        folder_path = dataset_dir / folder
        if folder_path.is_dir():
            actual_files = {p.name for p in folder_path.glob("*.json")}
            expected_files = set(files_map.keys())
            if actual_files != expected_files:
                extras = actual_files - expected_files
                missing = expected_files - actual_files
                if extras:
                    errors.append(f"Unexpected JSON files in {folder}: {', '.join(sorted(extras))}")
                if missing:
                    errors.append(f"Missing JSON files in {folder}: {', '.join(sorted(missing))}")

        for filename, expected_genre in files_map.items():
            path = folder_path / filename
            if not path.is_file():
                errors.append(f"Missing file: {path.relative_to(ROOT)}")
                continue
            total_files += 1
            try:
                wrapper = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")
                continue

            if not isinstance(wrapper, dict):
                errors.append(f"{path.relative_to(ROOT)} must be a JSON object with age_group, genre, and stories")
                continue
            missing_wk = WRAPPER_KEYS - wrapper.keys()
            extra_wk = wrapper.keys() - WRAPPER_KEYS
            if missing_wk:
                errors.append(f"{path.relative_to(ROOT)} missing wrapper keys: {', '.join(sorted(missing_wk))}")
            if extra_wk:
                errors.append(f"{path.relative_to(ROOT)} has unexpected wrapper keys: {', '.join(sorted(extra_wk))}")
            if wrapper.get("age_group") != expected_age:
                errors.append(f"{path.relative_to(ROOT)} age_group is {wrapper.get('age_group')!r}, expected {expected_age!r}")
            if wrapper.get("genre") != expected_genre:
                errors.append(f"{path.relative_to(ROOT)} genre is {wrapper.get('genre')!r}, expected {expected_genre!r}")

            data = wrapper.get("stories")
            if not isinstance(data, list):
                errors.append(f"{path.relative_to(ROOT)} 'stories' must be a JSON array")
                continue
            if len(data) != 3:
                errors.append(f"{path.relative_to(ROOT)} has {len(data)} stories, expected 3")

            for si, story in enumerate(data, 1):
                loc = f"{path.relative_to(ROOT)} story {si}"
                if not isinstance(story, dict):
                    errors.append(f"{loc} must be an object")
                    continue
                missing = STORY_KEYS - story.keys()
                extra = story.keys() - STORY_KEYS
                if missing:
                    errors.append(f"{loc} missing keys: {', '.join(sorted(missing))}")
                if extra:
                    errors.append(f"{loc} has unexpected keys: {', '.join(sorted(extra))}")
                if story.get("age_group") != expected_age:
                    errors.append(f"{loc} age_group is {story.get('age_group')!r}, expected {expected_age!r}")
                if story.get("genre") != expected_genre:
                    errors.append(f"{loc} genre is {story.get('genre')!r}, expected {expected_genre!r}")
                if not isinstance(story.get("moral"), str) or not story["moral"].strip():
                    errors.append(f"{loc} has no moral")
                if not isinstance(story.get("description"), str) or len(story["description"].split()) < 10:
                    errors.append(f"{loc} description is too short or missing")

                sid = story.get("story_id", "")
                ids.append(sid)
                titles.append(story.get("title", ""))
                all_stories.append(story)
                by_id[sid] = story
                story_file_by_id[sid] = path.relative_to(ROOT).as_posix()

                characters = story.get("characters")
                char_names: set[str] = set()
                if not isinstance(characters, list) or len(characters) < 2:
                    errors.append(f"{loc} needs at least two described characters")
                else:
                    for ch in characters:
                        if not isinstance(ch, dict):
                            errors.append(f"{loc} has a non-object character entry")
                            continue
                        if CHARACTER_KEYS - ch.keys() or ch.keys() - CHARACTER_KEYS:
                            errors.append(f"{loc} character has invalid keys")
                            continue
                        if not all(isinstance(ch[k], str) and ch[k].strip() for k in CHARACTER_KEYS):
                            errors.append(f"{loc} has a character missing name, role, or description")
                        else:
                            char_names.add(ch["name"])

                pages = story.get("pages")
                if not isinstance(pages, list) or len(pages) != 4:
                    errors.append(f"{loc} must contain exactly 4 pages")
                    continue
                total_pages += len(pages)
                for pi, page in enumerate(pages, 1):
                    ploc = f"{loc} ({sid}) page {pi}"
                    if not isinstance(page, dict):
                        errors.append(f"{ploc} must be an object")
                        continue
                    missing = PAGE_KEYS - page.keys()
                    extra = page.keys() - PAGE_KEYS
                    if missing:
                        errors.append(f"{ploc} missing keys: {', '.join(sorted(missing))}")
                    if extra:
                        errors.append(f"{ploc} has unexpected keys: {', '.join(sorted(extra))}")
                    if page.get("page_number") != pi:
                        errors.append(f"{ploc} has incorrect page_number")
                    if not isinstance(page.get("page_title"), str) or not page["page_title"].strip():
                        errors.append(f"{ploc} has empty page_title")

                    panels = page.get("panels")
                    if not isinstance(panels, list) or len(panels) != 3:
                        errors.append(f"{ploc} must contain exactly 3 panels")
                        continue
                    if pi == 4 and isinstance(story.get("moral"), str) and story["moral"].strip():
                        moral_text = story["moral"].strip().casefold()
                        page4_text = " ".join(
                            (
                                (p.get("narration", "") if isinstance(p.get("narration"), str) else "")
                                + " "
                                + " ".join(
                                    d.get("text", "")
                                    for d in (p.get("dialogue") or [])
                                    if isinstance(d, dict) and isinstance(d.get("text"), str)
                                )
                            )
                            for p in panels
                            if isinstance(p, dict)
                        ).casefold()
                        if moral_text not in page4_text:
                            errors.append(f"{ploc} does not include the story moral")
                    total_panels += len(panels)
                    for qi, panel in enumerate(panels, 1):
                        qloc = f"{ploc} panel {qi}"
                        if not isinstance(panel, dict):
                            errors.append(f"{qloc} must be an object")
                            continue
                        missing = PANEL_KEYS - panel.keys()
                        extra = panel.keys() - PANEL_KEYS
                        if missing:
                            errors.append(f"{qloc} missing keys: {', '.join(sorted(missing))}")
                        if extra:
                            errors.append(f"{qloc} has unexpected keys: {', '.join(sorted(extra))}")
                        for key in ("scene_description", "narration"):
                            if not isinstance(panel.get(key), str) or not panel[key].strip():
                                errors.append(f"{qloc} has empty or invalid {key}")

                        narration = panel.get("narration", "")
                        scene_text = panel.get("scene_description", "")
                        if isinstance(narration, str):
                            word_count = len(narration.split())
                            min_words = MIN_NARRATION_WORDS.get(expected_age, 15)
                            if word_count < min_words:
                                errors.append(
                                    f"{qloc} narration is too short ({word_count} words < {min_words})"
                                )
                            if any(marker in narration.casefold() for marker in PLACEHOLDER_MARKERS):
                                errors.append(f"{qloc} contains placeholder narration")
                        if isinstance(scene_text, str):
                            if len(scene_text.split()) < MIN_SCENE_WORDS:
                                errors.append(f"{qloc} scene_description is too short")
                            if any(marker in scene_text.casefold() for marker in PLACEHOLDER_MARKERS):
                                errors.append(f"{qloc} contains placeholder scene text")
                            if isinstance(narration, str) and scene_text.strip() == narration.strip():
                                errors.append(f"{qloc} scene_description duplicates narration")

                        dialogue = panel.get("dialogue")
                        if not isinstance(dialogue, list) or not dialogue:
                            errors.append(f"{qloc} needs at least one dialogue entry")
                        else:
                            for entry in dialogue:
                                if (
                                    not isinstance(entry, dict)
                                    or DIALOGUE_KEYS - entry.keys()
                                    or entry.keys() - DIALOGUE_KEYS
                                ):
                                    errors.append(f"{qloc} has an invalid dialogue entry")
                                    continue
                                if not all(isinstance(entry[k], str) and entry[k].strip() for k in DIALOGUE_KEYS):
                                    errors.append(f"{qloc} has empty or invalid dialogue text")
                                elif char_names and entry["character"] not in char_names:
                                    errors.append(
                                        f"{qloc} speaker '{entry['character']}' is not listed in characters"
                                    )
                        if panel.get("panel_number") != qi:
                            errors.append(f"{qloc} has incorrect panel_number")

    if len(expected_folders) != 3 or len(actual_folders) != 3:
        errors.append(f"Found {len(actual_folders)} age-group folders, expected 3")
    if total_files != 18:
        errors.append(f"Found {total_files} genre JSON files, expected 18")
    if len(all_stories) != 54:
        errors.append(f"Found {len(all_stories)} stories, expected 54")
    if len(set(ids)) != len(ids):
        errors.append("Duplicate story IDs found")
    if len(set(titles)) != len(titles):
        errors.append("Duplicate story titles found")
    if total_pages != 216:
        errors.append(f"Total page count is {total_pages}, expected 216")
    if total_panels != 648:
        errors.append(f"Total panel count is {total_panels}, expected 648")

    for support_file in (dataset_dir / "story_index.json", ROOT / "schemas" / "story_schema.json"):
        if not support_file.is_file():
            errors.append(f"Missing file: {support_file.relative_to(ROOT)}")
            continue
        try:
            support_data = json.loads(support_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid JSON in {support_file.relative_to(ROOT)}: {exc}")
            continue
        if support_file.name == "story_index.json":
            if not isinstance(support_data, list) or len(support_data) != 54:
                errors.append("dataset/story_index.json must contain exactly 54 index entries")
            else:
                required_index = {"story_id", "title", "age_group", "genre", "file_path", "moral"}
                for entry in support_data:
                    if not isinstance(entry, dict) or required_index - entry.keys():
                        errors.append("Story index contains an entry missing required fields")
                        break
                if len({e.get("story_id") for e in support_data if isinstance(e, dict)}) != 54:
                    errors.append("Story index contains missing or duplicate story IDs")
                if {e.get("story_id") for e in support_data if isinstance(e, dict)} != set(by_id):
                    errors.append("Story index IDs do not match the completed story files")
                for entry in support_data:
                    if not isinstance(entry, dict):
                        continue
                    story = by_id.get(entry.get("story_id"))
                    if story and any(entry.get(k) != story.get(k) for k in ("title", "age_group", "genre", "moral")):
                        errors.append(f"Story index metadata differs for {entry.get('story_id')}")
                    if story and not isinstance(entry.get("file_path"), str):
                        errors.append(f"Story index has invalid file path for {entry.get('story_id')}")
                    if story and entry.get("file_path") != story_file_by_id.get(entry.get("story_id")):
                        errors.append(f"Story index file path does not point to {entry.get('story_id')}")
        elif not isinstance(support_data, dict) or support_data.get("$schema") is None:
            errors.append("schemas/story_schema.json is not a JSON Schema object")

    summary = {
        "age_groups": len(actual_folders),
        "files": total_files,
        "stories": len(all_stories),
        "pages": total_pages,
        "panels": total_panels,
    }
    return errors, summary


if __name__ == "__main__":
    problems, stats = validate()
    if problems:
        print("VALIDATION FAILED")
        print("\n".join(f"- {error}" for error in problems))
        sys.exit(1)
    print("VALIDATION PASSED")
    print(
        f"{stats['age_groups']} age groups | {stats['files']} genre files | "
        f"{stats['stories']} stories | {stats['pages']} pages | {stats['panels']} panels"
    )
    print("All JSON files parse; wrapper metadata, schema keys, speakers, scene descriptions, narrations, morals, IDs, and story_index.json are valid.")
