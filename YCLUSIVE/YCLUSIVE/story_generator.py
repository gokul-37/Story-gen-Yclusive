"""Generate original, text-only 4-scene children's story concepts.

Strictly text-only: no image prompts, image-generation calls, or image URLs.
Aligned with the exact 3 age groups and 18 genres in the Yclusive dataset:
- 3-5 Years: Animal & Pets, Good Habits, Kindness, Faith, Friendship, Honesty
- 6-10 Years: Animal Adventures, Fantasy, Superhero, Historical Adventure, Inspirational, Science Fiction
- 11-15 Years: Friendship, Mystery & Thriller, Sports, Ancient Myths, Epic Adventures, Legendary Heroes
"""
from __future__ import annotations

import random
import re
from datetime import datetime, timezone

AGE_CATEGORIES = [
    {
        "id": "all",
        "label": "All Age",
        "description": "All 54 stories across ages 3–15 and all 18 genre groups",
        "dataset_groups": ["3-5", "6-10", "11-15"],
        "icon": "users",
    },
    {
        "id": "3-5",
        "label": "3–5 Years",
        "description": "Animal & Pets, Good Habits, Kindness, Faith, Friendship, Honesty",
        "dataset_groups": ["3-5"],
        "icon": "baby",
    },
    {
        "id": "6-10",
        "label": "6–10 Years",
        "description": "Animal Adventures, Fantasy, Superhero, Historical Adventure, Inspirational, Science Fiction",
        "dataset_groups": ["6-10"],
        "icon": "grad",
    },
    {
        "id": "11-15",
        "label": "11–15 Years",
        "description": "Friendship, Mystery & Thriller, Sports, Ancient Myths, Epic Adventures, Legendary Heroes",
        "dataset_groups": ["11-15"],
        "icon": "rocket",
    },
]

AGE_CATEGORY_MAP = {item["id"]: item for item in AGE_CATEGORIES}

DATASET_TO_CATEGORY = {
    "3-5": "3-5",
    "6-10": "6-10",
    "11-15": "11-15",
}

THEME_PRESETS = {
    "all": [
        "Animal & Pets",
        "Good Habits",
        "Kindness",
        "Faith",
        "Friendship",
        "Honesty",
        "Animal Adventures",
        "Fantasy",
        "Superhero",
        "Historical Adventure",
        "Inspirational",
        "Science Fiction",
        "Mystery & Thriller",
        "Sports",
        "Ancient Myths",
        "Epic Adventures",
        "Legendary Heroes",
    ],
    "3-5": [
        "Animal & Pets",
        "Good Habits",
        "Kindness",
        "Faith",
        "Friendship",
        "Honesty",
    ],
    "6-10": [
        "Animal Adventures",
        "Fantasy",
        "Superhero",
        "Historical Adventure",
        "Inspirational",
        "Science Fiction",
    ],
    "11-15": [
        "Friendship",
        "Mystery & Thriller",
        "Sports",
        "Ancient Myths",
        "Epic Adventures",
        "Legendary Heroes",
    ],
}

THEME_ELEMENTS = {
    "Animal & Pets": {
        "settings": [
            "a sunny backyard garden beside a cozy doghouse",
            "a quiet living room window where warm light warms the rug",
            "a leafy park path dotted with soft clover",
        ],
        "companions": ["Pip the Puppy", "Mittens the Kitten", "Button the Bunny"],
        "sparks": ["a lost red collar bell", "a trail of tiny pawprints", "a soft cozy blanket"],
        "wonders": [
            "help every little pet feel safe and loved",
            "guide a nervous kitten back to a cozy basket",
            "bring gentle smiles across the sunny garden",
        ],
        "morals": [
            "Kindness and patience help pets feel safe and loved.",
            "Gentle care means noticing what a small friend needs.",
        ],
    },
    "Good Habits": {
        "settings": [
            "a bright morning bedroom lit with golden sunshine",
            "a cheerful kitchen table ready for breakfast",
            "a tidy bathroom sparkling with soap bubbles",
        ],
        "companions": ["Morning Bird", "Tidy Bear", "Captain Bubbles"],
        "sparks": ["a colorful morning routine map", "a shiny soapy bubble trail", "a tiny star sticker chart"],
        "wonders": [
            "turn a messy morning rush into a smooth happy dance",
            "make clean hands and tidy toys feel like a playful game",
            "save extra time for smiles and sunny play",
        ],
        "morals": [
            "Small steady habits make busy days calm and cheerful.",
            "Taking care of yourself helps every day start right.",
        ],
    },
    "Kindness": {
        "settings": [
            "a bright classroom art table full of crayons",
            "a sunny neighborhood park bench after rain",
            "a cheerful block corner shared by friends",
        ],
        "companions": ["Sunny Sparrow", "Grandma Mae", "Little Robin"],
        "sparks": ["a shared red crayon", "a folded paper crown", "a warm helping note"],
        "wonders": [
            "turn a sad frown into a bright shared smile",
            "make room for every friend in the circle",
            "fill the whole corner with giggles and teamwork",
        ],
        "morals": [
            "One small act of kindness can brighten someone's whole day.",
            "Sharing makes room for everyone's happy ideas.",
        ],
    },
    "Faith": {
        "settings": [
            "a quiet window sill glowing with a warm evening lantern",
            "a peaceful community garden in early spring",
            "a gentle wooden footbridge beneath calm twilight clouds",
        ],
        "companions": ["Grandma", "Auntie Salma", "Kind Neighbor"],
        "sparks": ["a glowing window lantern", "a tiny planted seed", "a quiet hopeful wish"],
        "wonders": [
            "bring calm hope when evening plans suddenly change",
            "help a tiny green sprout reach toward the warm light",
            "fill the room with steady courage and warm songs",
        ],
        "morals": [
            "Faith and hope help steady our hearts when plans change.",
            "Some good things grow with trust, patience, and care.",
        ],
    },
    "Friendship": {
        "settings": [
            "a breezy hilltop park perfect for flying colorful kites",
            "a treehouse courtyard humming with friendly voices",
            "a sunlit community center table covered in paper crafts",
        ],
        "companions": ["Best Friend Maya", "Sky Guide", "Clubmate Leo"],
        "sparks": ["a half-finished friendship note", "a tangled kite string", "a shared star map"],
        "wonders": [
            "turn a disagreement into a stronger shared plan",
            "welcome every shy newcomer right into the circle",
            "light up the evening with trust and laughter",
        ],
        "morals": [
            "Listening closely helps friends grow stronger together.",
            "Real friendship makes room for everyone's voice.",
        ],
    },
    "Honesty": {
        "settings": [
            "a sunny classroom art room with a giant garden mural",
            "a warm family kitchen after a picnic",
            "a cozy library desk smelling of paper pages",
        ],
        "companions": ["Ms. Noor", "Librarian Jo", "Big Brother Sam"],
        "sparks": ["a bright paint smudge", "a damp library book", "one last shared cookie"],
        "wonders": [
            "turn an honest mistake into a creative fix together",
            "rebuild trust with a brave and truthful apology",
            "help everyone respond kindly and fairly",
        ],
        "morals": [
            "Telling the truth lets people fix mistakes together.",
            "Honesty and a sincere apology build lasting trust.",
        ],
    },
    "Animal Adventures": {
        "settings": [
            "a winding pine-forest river glowing beneath soft moonlight",
            "a wide wildflower meadow below a crisp blue ridge",
            "a misty lantern marsh lit by drifting fireflies",
        ],
        "companions": ["Pax the Heron", "Bram the Marmot", "Kito the Fox"],
        "sparks": ["a lost message pouch", "a fading meadow spring", "a trail of glowing pawprints"],
        "wonders": [
            "guide every woodland creature safely past the flooded bend",
            "restore clear water to the quiet meadow bees",
            "lead a missing cub straight home beneath the stars",
        ],
        "morals": [
            "Good adventures rely on teamwork, alertness, and care for nature.",
            "Different strengths work best when shared kindly.",
        ],
    },
    "Fantasy": {
        "settings": [
            "an ancient oak tree hiding a tiny glowing library door",
            "a misty mountain workshop above floating white clouds",
            "a moonlit valley of whispering silver streams",
        ],
        "companions": ["Moss the Book Sprite", "Clockwork Dragon", "Sky Guide"],
        "sparks": ["a hidden treasure clue", "a trail of sparkling stardust", "a glowing story leaf"],
        "wonders": [
            "light up the whole sky in pastel pink and turquoise",
            "restore every faded leaf on the old storybook oak",
            "awaken gentle lantern music across the valley",
        ],
        "morals": [
            "Imagination and kindness can turn any moment into magic.",
            "Patience and listening solve problems that force cannot.",
        ],
    },
    "Superhero": {
        "settings": [
            "a bustling sunlit city corner beneath fluttering banners",
            "a hillside town framed by rocky trails and lookout towers",
            "a glowing rooftop festival filled with soaring paper kites",
        ],
        "companions": ["Volt the Helper Bot", "Crossing Guard Kai", "Echo"],
        "sparks": ["a broken crosswalk beacon", "a tangled kite line", "a glowing rescue signal"],
        "wonders": [
            "guide families safely across the busy evening square",
            "turn a noisy echo into a calm helping path",
            "keep the whole festival glowing safely under the stars",
        ],
        "morals": [
            "Real heroes use good judgment, teamwork, and care for everyone's safety.",
            "Power works best when it is controlled and shared wisely.",
        ],
    },
    "Historical Adventure": {
        "settings": [
            "a busy 15th-century harbor lined with wooden spice ships",
            "a stone medieval town square preparing for a winter festival",
            "a starlit scholar's courtyard filled with brass astrolabes",
        ],
        "companions": ["Harbor Pilot Tomas", "Master Vela", "Cousin Yusuf"],
        "sparks": ["a salt-blurred delivery map", "a coded margin note", "a cracked bronze festival bell"],
        "wonders": [
            "guide the waiting boats through a hidden safe channel",
            "ring a clear signal across the snowy market square",
            "preserve a priceless book inside a dry stone cabinet",
        ],
        "morals": [
            "Careful observation and local wisdom protect whole communities.",
            "Patient study preserves knowledge for future generations.",
        ],
    },
    "Inspirational": {
        "settings": [
            "a crisp morning running track glowing in early dawn light",
            "a sunlit school music room humming with practice scales",
            "a bustling makerspace filled with wooden model bridges",
        ],
        "companions": ["Coach Mateo", "Ms. Patel", "Teammate Ethan"],
        "sparks": ["a steady pacing notebook", "a tricky concert solo page", "a lightweight bridge frame"],
        "wonders": [
            "cross the finish line with calm, steady determination",
            "perform every phrase with confidence after a tiny slip",
            "hold up every test weight through creative revision",
        ],
        "morals": [
            "Steady practice builds skill, and mistakes never erase progress.",
            "Curiosity and revision turn setbacks into growth.",
        ],
    },
    "Science Fiction": {
        "settings": [
            "a glass-domed greenhouse on a quiet moon of Jupiter",
            "a small orbital repair ship watching shimmering Earth arcs",
            "an under-ice research habitat glowing with cool cyan lights",
        ],
        "companions": ["Rover Pip", "Station Engineer Bo", "Flight Lead Sol"],
        "sparks": ["a repeating green-crater signal", "a drifting legacy satellite", "a cooling water-loop alert"],
        "wonders": [
            "decode the pulse as harmless ice shifting beside a warm vent",
            "guide an old satellite safely clear of the weather network",
            "save the habitat's test seedlings with a clever insulated wrap",
        ],
        "morals": [
            "Evidence and careful revision are stronger than a thrilling guess.",
            "Resilient explorers learn from failure and protect what matters.",
        ],
    },
    "Mystery & Thriller": {
        "settings": [
            "a quiet clocktower museum humming softly after closing",
            "a windswept coastal reserve emerging at low twilight tide",
            "a locked school greenhouse lit by silver moonlight",
        ],
        "companions": ["Archivist Omar", "Ranger Beck", "Caretaker Dev"],
        "sparks": ["an unexplained extra midnight chime", "a trail of vanishing tide prints", "a missing brass greenhouse key"],
        "wonders": [
            "trace the spooky sound to a harmless warming attic bracket",
            "verify camera logs to uncover a flapping rescue tarp",
            "locate the missing key safely without jumping to fear",
        ],
        "morals": [
            "A mystery deserves calm evidence before fear decides the answer.",
            "Observation and responsible reporting keep everyone safe.",
        ],
    },
    "Sports": {
        "settings": [
            "a packed indoor volleyball gym echoing with cheers",
            "a winding riverside cross-country course at sunrise",
            "a bright basketball court during playoff practice week",
        ],
        "companions": ["Coach Ren", "Relay Partner Mina", "Captain Malik"],
        "sparks": ["a new set of quiet hand signals", "a hill-pacing route card", "a smart rebound spacing plan"],
        "wonders": [
            "sync the whole squad without a single missed call",
            "make a clean muddy-bend handoff to finish strong",
            "secure key rebounds through calm teamwork and safety",
        ],
        "morals": [
            "Communication and trust turn individual talent into team success.",
            "Smart preparation keeps competition fair and safe.",
        ],
    },
    "Ancient Myths": {
        "settings": [
            "ancient Athens glowing with bronze festival lamps",
            "a mythic island labyrinth carved beneath Mount Ida",
            "a serene terraced garden where spring meets winter",
        ],
        "companions": ["Potter Mnes", "Damon the Scout", "Elder Demeter"],
        "sparks": ["a cracked temple owl", "an unraveling guide thread", "a sudden frost warning"],
        "wonders": [
            "honor a visible gold-slipped repair before the procession",
            "map the safe airflow passage out of the stone maze",
            "shelter tender shoots selectively through the winter chill",
        ],
        "morals": [
            "Wisdom faces uncertainty with skill, honesty, and courage.",
            "True strength knows both when to protect and when to rest.",
        ],
    },
    "Epic Adventures": {
        "settings": [
            "a stormy mountain pass high above the kingdom of Vey",
            "an ancient tidal causeway linking two distant islands",
            "a volcanic citadel overlooking wide valley villages",
        ],
        "companions": ["Tovan the Lantern Keeper", "Cartographer Cass", "Rook"],
        "sparks": ["a covered beacon ember", "a sinking causeway chart", "an ancient lava-gate relic"],
        "wonders": [
            "relight the ridge beacon to warn the valley in time",
            "reunite across a hidden channel to guide rescuers safely",
            "open a cooled diversion path that shields every village",
        ],
        "morals": [
            "An epic promise matters most when it serves the people around you.",
            "Power deserves accountability to everyone it affects.",
        ],
    },
    "Legendary Heroes": {
        "settings": [
            "an ancient misty grove guarded by oak shields",
            "a forested trial course framed by towering pines",
            "a legendary twilight harbor readying wooden oars",
        ],
        "companions": ["Scout Eira", "Runner Atalanta", "Captain Sinbad"],
        "sparks": ["a distant rumor of torches", "a rival's broken bowstring", "a shifting current hidden by mist"],
        "wonders": [
            "calm panic by proving approaching lights are peaceful merchants",
            "pause the trial fairly so both runners finish on merit",
            "steer safely around the hidden reef using star soundings",
        ],
        "morals": [
            "Bravery checks facts first and protects people from panic.",
            "True leadership listens to expertise and honors fairness.",
        ],
    },
}

SCENE_TITLES_BY_AGE = {
    "all": [
        "A Spark of Wonder",
        "Into the Wonder",
        "The Big Moment",
        "A Joyful Celebration",
    ],
    "3-5": [
        "A Little Discovery",
        "Into the Wonder",
        "The Helping Moment",
        "A Happy Celebration",
    ],
    "6-10": [
        "A Magical Clue",
        "Into the Wonder",
        "The Big Moment",
        "A Joyful Celebration",
    ],
    "11-15": [
        "The First Signal",
        "Into the Unknown",
        "The Turning Point",
        "A Shared Discovery",
    ],
}

MOOD_PALETTES = ["sunrise-mist", "starlit-indigo", "moonlit-ocean", "golden-hearth"]


def _clean_text(value: str | None, fallback: str, max_len: int = 60) -> str:
    if not value:
        return fallback
    cleaned = re.sub(r"\s+", " ", value).strip()
    return cleaned[:max_len] if cleaned else fallback


def _slug_id(hero: str, rng: random.Random) -> str:
    prefix = re.sub(r"[^A-Za-z0-9]", "", hero).upper()[:4] or "YCL"
    stamp = datetime.now(timezone.utc).strftime("%H%M")
    return f"GEN-{prefix}-{stamp}{rng.randint(10, 99)}"


def _pick_theme(age_category: str, requested_theme: str | None, rng: random.Random) -> str:
    allowed = THEME_PRESETS.get(age_category, THEME_PRESETS["all"])
    if requested_theme and requested_theme in allowed and requested_theme in THEME_ELEMENTS:
        return requested_theme
    return rng.choice(allowed)


def _scene_texts(
    age_category: str,
    hero: str,
    companion: str,
    setting: str,
    spark: str,
    wonder: str,
    theme: str,
) -> list[dict]:
    titles = SCENE_TITLES_BY_AGE.get(age_category, SCENE_TITLES_BY_AGE["all"])
    theme_lower = theme.lower()

    if age_category == "3-5":
        return [
            {
                "scene_number": 1,
                "scene_title": titles[0],
                "speaker": companion,
                "dialogue": f"Look, {hero}! I spotted {spark} right over here!",
                "narration": f"In {setting}, {hero} saw something bright and friendly. {hero} smiled warmly at {companion}, ready for a happy little adventure.",
                "scene_description": f"Warm gentle light fills {setting}. {hero} kneels beside {companion} as {spark} rests softly right in front of them.",
                "mood": MOOD_PALETTES[0],
                "badge_label": hero,
            },
            {
                "scene_number": 2,
                "scene_title": titles[1],
                "speaker": companion,
                "dialogue": f"Come along, {hero}! Let's follow {spark} step by step!",
                "narration": f"With a cheerful grin, {hero} followed the gentle trail deeper into {spark}. Every easy step brought a kind surprise.",
                "scene_description": f"A peaceful twilight path winds through {setting}. {hero} looks upward in wonder as soft sparkles drift above.",
                "mood": MOOD_PALETTES[1],
                "badge_label": hero,
            },
            {
                "scene_number": 3,
                "scene_title": titles[2],
                "speaker": hero,
                "dialogue": "If we share and stay kind, we can fix this together!",
                "narration": f"When the path felt tricky, {hero} took a calm breath and worked kindly with {companion} to {wonder}.",
                "scene_description": f"Soft moonlight reflects across calm blue water beside {hero} and {companion}. Gentle pastel pink and turquoise light glows overhead.",
                "mood": MOOD_PALETTES[2],
                "badge_label": hero,
            },
            {
                "scene_number": 4,
                "scene_title": titles[3],
                "speaker": "Everyone",
                "dialogue": f"Hooray for {hero}! What a wonderful {theme_lower} story!",
                "narration": f"Back home with a happy heart, {hero} learned that kindness and care turn simple days into bright moments.",
                "scene_description": f"A glowing open storybook rests softly among smiling friends beneath warm floating lanterns and a gentle crescent moon.",
                "mood": MOOD_PALETTES[3],
                "badge_label": hero,
            },
        ]

    if age_category == "11-15":
        return [
            {
                "scene_number": 1,
                "scene_title": titles[0],
                "speaker": companion,
                "dialogue": f"Wait a second, {hero}—this clue points straight toward {spark}.",
                "narration": f"Dusk settled over {setting} as {hero} noticed a detail everyone else had missed. Beside {companion}, a quiet evening became a real challenge.",
                "scene_description": f"Silver twilight stretches over {setting}. {hero} examines {spark} closely while {companion} compares markings against a notebook.",
                "mood": MOOD_PALETTES[0],
                "badge_label": hero,
            },
            {
                "scene_number": 2,
                "scene_title": titles[1],
                "speaker": companion,
                "dialogue": f"Stay sharp, {hero}. Following {spark} is just getting started.",
                "narration": f"Steady and observant, {hero} traced every clue deeper into {spark}, balancing curiosity with careful judgment as night settled overhead.",
                "scene_description": f"A quiet ridge meets a wide field of stars above {setting}. {hero} pauses, scanning the horizon under shifting twilight clouds.",
                "mood": MOOD_PALETTES[1],
                "badge_label": hero,
            },
            {
                "scene_number": 3,
                "scene_title": titles[2],
                "speaker": hero,
                "dialogue": "If we check our facts and work together, we can solve this cleanly.",
                "narration": f"When an unexpected setback challenged their first plan, {hero} stayed calm, checked the evidence alongside {companion}, and worked to {wonder}.",
                "scene_description": f"Moonlight shimmers across wide water beside a warm lantern carried by {hero} and {companion}. Pastel pink and turquoise light breaks across the sky.",
                "mood": MOOD_PALETTES[2],
                "badge_label": hero,
            },
            {
                "scene_number": 4,
                "scene_title": titles[3],
                "speaker": "Everyone",
                "dialogue": f"Well done, {hero}. That {theme_lower} journey brought everyone together.",
                "narration": f"Gathered beneath warm lights later that night, {hero} reflected that lasting courage means questioning carefully and sharing credit with the team.",
                "scene_description": f"An open chronicle glows under amber lanterns surrounded by teammates beneath a crescent moon and clear stars.",
                "mood": MOOD_PALETTES[3],
                "badge_label": hero,
            },
        ]

    # Default / 6–10 Years
    return [
        {
            "scene_number": 1,
            "scene_title": titles[0],
            "speaker": companion,
            "dialogue": f"Look closely, {hero}! Today brought us {spark}!",
            "narration": f"As dusk settled softly over {setting}, {hero} spotted something shimmering like an invitation. With a hopeful smile, {hero} stepped beside {companion} to begin.",
            "scene_description": f"Warm evening light blends into twilight across {setting}. {hero} looks up full of wonder as {spark} gleams softly beside {companion}.",
            "mood": MOOD_PALETTES[0],
            "badge_label": hero,
        },
        {
            "scene_number": 2,
            "scene_title": titles[1],
            "speaker": companion,
            "dialogue": f"Follow me, {hero}! Our {spark} is just getting started!",
            "narration": f"With a cheerful smile, {hero} followed a trail of sparkling stardust deeper into {spark}. Every turn brought fresh wonder and discovery.",
            "scene_description": f"Beneath a deep starry sky streaked by a golden shooting star, {hero} pauses on a mossy rock framed by tall dark pines and drifting sparkles.",
            "mood": MOOD_PALETTES[1],
            "badge_label": hero,
        },
        {
            "scene_number": 3,
            "scene_title": titles[2],
            "speaker": hero,
            "dialogue": "If we work together and stay brave, we can light up the whole sky!",
            "narration": f"When the path grew tricky, {hero} used kindness and clever teamwork with {companion} to {wonder}.",
            "scene_description": f"A calm crescent moon reflects across glassy water. A glowing lantern boat glides beside {hero} and {companion} as pastel pink and turquoise light blooms overhead.",
            "mood": MOOD_PALETTES[2],
            "badge_label": hero,
        },
        {
            "scene_number": 4,
            "scene_title": titles[3],
            "speaker": "Everyone",
            "dialogue": f"Hooray for {hero}! What an unforgettable {theme_lower} adventure!",
            "narration": f"Returning home with a heart full of wonder, {hero} knew that imagination and teamwork can turn any moment into magic.",
            "scene_description": f"Friends gather happily around an open golden storybook glowing beneath floating sky lanterns, twinkling stars, and a gentle crescent moon.",
            "mood": MOOD_PALETTES[3],
            "badge_label": hero,
        },
    ]


def generate_story_concept(
    hero_name: str | None = None,
    age_category: str = "all",
    theme: str | None = None,
    companion: str | None = None,
    spark: str | None = None,
    seed: int | None = None,
) -> dict:
    """Create a complete 4-scene, text-only story concept dictionary."""
    if age_category not in AGE_CATEGORY_MAP:
        age_category = "all"

    rng = random.Random(seed)
    chosen_theme = _pick_theme(age_category, theme, rng)
    elements = THEME_ELEMENTS[chosen_theme]

    hero = _clean_text(hero_name, "Aru", max_len=32)
    chosen_companion = _clean_text(companion, rng.choice(elements["companions"]), max_len=40)
    chosen_spark = _clean_text(spark, rng.choice(elements["sparks"]), max_len=60)
    setting = rng.choice(elements["settings"])
    wonder = rng.choice(elements["wonders"])
    moral = rng.choice(elements["morals"])

    scenes = _scene_texts(
        age_category=age_category,
        hero=hero,
        companion=chosen_companion,
        setting=setting,
        spark=chosen_spark,
        wonder=wonder,
        theme=chosen_theme,
    )

    age_info = AGE_CATEGORY_MAP[age_category]
    title = f"{hero} and {chosen_spark[:1].upper() + chosen_spark[1:]}"
    if chosen_spark.lower().startswith(("a ", "an ", "the ")):
        title = f"{hero} and the {re.sub(r'^(a |an |the )', '', chosen_spark, flags=re.IGNORECASE).title()}"

    return {
        "story_id": _slug_id(hero, rng),
        "title": title,
        "age_category": age_category,
        "age_group": age_category if age_category != "all" else "6-10",
        "age_label": age_info["label"],
        "genre": chosen_theme,
        "hero_name": hero,
        "description": (
            f"Follow {hero} and {chosen_companion} through {setting} as they uncover {chosen_spark}, "
            f"face a turning point, and learn how to {wonder}. Text-only story concept — no images generated."
        ),
        "characters": [
            {
                "name": hero,
                "role": "Main protagonist",
                "description": f"A curious, kind-hearted adventurer leading this {age_info['label']} {chosen_theme.lower()} story.",
            },
            {
                "name": chosen_companion,
                "role": "Guide & companion",
                "description": f"A steady, encouraging companion who helps {hero} follow {chosen_spark}.",
            },
        ],
        "moral": moral,
        "text_only": True,
        "images_generated": False,
        "scenes": scenes,
    }
