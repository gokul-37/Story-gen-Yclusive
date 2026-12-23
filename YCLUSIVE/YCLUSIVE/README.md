# Yclusive Children's Comic Story Dataset

This project contains 54 original, text-only comic stories for readers ages 3–15. Each story has four pages with three written panels per page. Every panel includes a scene description, substantial story narration, and character dialogue. There are no image prompts, image-generation calls, or image-processing features in this project.

## Contents

- `dataset/age_3_5/` through `dataset/age_13_15/` hold the 18 genre files, with three stories in each file.
- `dataset/story_index.json` lists every story's ID, title, age group, genre, file path, and moral.
- `schemas/story_schema.json` describes the shape of one story object.
- `app.py` serves a predefined story by ID through Flask.
- `build_dataset.py` builds the JSON files from the story source records and authored panel scripts in this project.
- `story_expansions.py` contains the twelve written narration beats and dialogue lines for every story.
- `validate_dataset.py` checks required files, JSON syntax, story/page/panel counts, written narration and scene text, character details, index consistency, and duplicate IDs or titles.

## Retrieve a predefined story with Python

The index provides the file path for each story. This example finds a story by its stable ID and loads it from its genre file.

```python
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
index = json.loads((ROOT / "dataset" / "story_index.json").read_text(encoding="utf-8"))

def get_story(story_id: str) -> dict:
    match = next((row for row in index if row["story_id"] == story_id), None)
    if match is None:
        raise KeyError(f"Unknown story ID: {story_id}")
    stories = json.loads((ROOT / match["file_path"]).read_text(encoding="utf-8"))
    return next(story for story in stories if story["story_id"] == story_id)

story = get_story("HAB-01")
print(story["title"])
```

## Serve stories with Flask

Install Flask with `python -m pip install flask`, then run `python app.py`. Request `http://127.0.0.1:5000/stories/HAB-01` to get a predefined story as JSON. Replace `HAB-01` with any ID from `dataset/story_index.json`.

## Validate the dataset

From the project root, run:

```bash
python validate_dataset.py
```

The validator exits with status 1 and lists any detected issue. A successful run reports 18 files, 54 stories, 216 pages, and 648 panels.
