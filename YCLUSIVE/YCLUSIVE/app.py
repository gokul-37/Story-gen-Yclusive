"""Serve the Yclusive comic story UI, concept generator, and JSON API over HTTP."""
import json
from pathlib import Path

from flask import Flask, jsonify, render_template, request

from story_generator import (
    AGE_CATEGORIES,
    AGE_CATEGORY_MAP,
    DATASET_TO_CATEGORY,
    THEME_PRESETS,
    generate_story_concept,
)

ROOT = Path(__file__).resolve().parent
INDEX_PATH = ROOT / "dataset" / "story_index.json"


def load_index() -> list[dict]:
    rows = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    for row in rows:
        category = DATASET_TO_CATEGORY.get(row.get("age_group", ""), "all")
        row["age_category"] = category
        row["age_label"] = AGE_CATEGORY_MAP[category]["label"]
    return rows


app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/read/<story_id>")
def read_story_page(story_id: str):
    return render_template("index.html", initial_story_id=story_id)


@app.get("/api/stories")
def stories_index():
    index = load_index()
    return jsonify({
        "story_count": len(index),
        "age_categories": AGE_CATEGORIES,
        "stories": index,
    })


@app.get("/api/generate/options")
def generate_options():
    return jsonify({
        "age_categories": AGE_CATEGORIES,
        "theme_presets": THEME_PRESETS,
        "text_only": True,
        "images_generated": False,
    })


@app.post("/api/generate")
def generate_story():
    payload = request.get_json(silent=True) or {}
    story = generate_story_concept(
        hero_name=payload.get("hero_name"),
        age_category=str(payload.get("age_category", "all")),
        theme=payload.get("theme"),
        companion=payload.get("companion"),
        spark=payload.get("spark"),
        seed=payload.get("seed"),
    )
    return jsonify(story)


@app.get("/stories/<story_id>")
def story_by_id(story_id: str):
    index = load_index()
    match = next((row for row in index if row["story_id"] == story_id), None)
    if match is None:
        return jsonify({"error": "Story not found"}), 404

    stories_path = ROOT / match["file_path"]
    raw_data = json.loads(stories_path.read_text(encoding="utf-8"))
    stories = raw_data["stories"] if isinstance(raw_data, dict) else raw_data
    story = next((item for item in stories if item["story_id"] == story_id), None)
    if story is None:
        return jsonify({"error": "Story index entry has no matching story"}), 500
    story["age_category"] = match["age_category"]
    story["age_label"] = match["age_label"]
    return jsonify(story)


if __name__ == "__main__":
    app.run(debug=True)
