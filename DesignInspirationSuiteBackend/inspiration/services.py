import json
import requests
from django.conf import settings


PALETTE_PROMPT = """You are a creative design assistant. Generate a color palette and typography pairing for the following mood/vibe.

Vibe: "{vibe}"

Respond ONLY with valid JSON. No explanation, no markdown, no backticks. Just the raw JSON object:
{{
  "palette_name": "a poetic short name for this palette",
  "colors": [
    {{"name": "color name", "hex": "#RRGGBB", "role": "primary"}},
    {{"name": "color name", "hex": "#RRGGBB", "role": "secondary"}},
    {{"name": "color name", "hex": "#RRGGBB", "role": "accent"}},
    {{"name": "color name", "hex": "#RRGGBB", "role": "background"}},
    {{"name": "color name", "hex": "#RRGGBB", "role": "text"}}
  ],
  "typography": {{
    "heading": "Google Font name for headings",
    "body": "Google Font name for body text",
    "accent": "Google Font name for accent/display text"
  }},
  "mood_keywords": ["keyword1", "keyword2", "keyword3", "keyword4", "keyword5"],
  "description": "2-3 sentences describing the mood and feel of this palette"
}}"""


MOODBOARD_PROMPT = """You are a creative design assistant. Generate a moodboard concept for the following mood/vibe.

Vibe: "{vibe}"

Respond ONLY with valid JSON. No explanation, no markdown, no backticks. Just the raw JSON object:
{{
  "title": "a poetic short title for this moodboard",
  "colors": [
    {{"name": "color name", "hex": "#RRGGBB", "role": "primary"}},
    {{"name": "color name", "hex": "#RRGGBB", "role": "secondary"}},
    {{"name": "color name", "hex": "#RRGGBB", "role": "accent"}},
    {{"name": "color name", "hex": "#RRGGBB", "role": "background"}},
    {{"name": "color name", "hex": "#RRGGBB", "role": "text"}}
  ],
  "typography": {{
    "heading": "Google Font name for headings",
    "body": "Google Font name for body text",
    "accent": "Google Font name for accent/display text"
  }},
  "mood_keywords": ["keyword1", "keyword2", "keyword3", "keyword4", "keyword5"],
  "description": "2-3 sentences describing the mood and feel of this moodboard",
  "image_search_queries": ["query1 for unsplash", "query2 for unsplash", "query3 for unsplash"],
  "layout_suggestions": [
    "Layout tip 1 (e.g. use generous whitespace)",
    "Layout tip 2 (e.g. pair serif headings with sans-serif body)",
    "Layout tip 3 (e.g. use the accent color sparingly)"
  ]
}}"""


def call_ollama(prompt: str) -> dict:
    """Call local Ollama API and return parsed JSON response."""
    url = f"{settings.OLLAMA_BASE_URL}/api/generate"
    payload = {
        "model": settings.OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json",
    }
    response = requests.post(url, json=payload, timeout=120)
    response.raise_for_status()
    data = response.json()
    raw = data.get('response', '{}')
    return json.loads(raw)


def fetch_unsplash_images(queries: list[str], per_query: int = 2) -> list[dict]:
    """Fetch images from Unsplash for a list of search queries."""
    images = []
    access_key = settings.UNSPLASH_ACCESS_KEY

    if access_key == 'YOUR_UNSPLASH_ACCESS_KEY':
        return []

    for query in queries[:3]:  # max 3 queries
        try:
            url = 'https://api.unsplash.com/search/photos'
            params = {
                'query': query,
                'per_page': per_query,
                'orientation': 'landscape',
                'client_id': access_key,
            }
            resp = requests.get(url, params=params, timeout=10)
            resp.raise_for_status()
            results = resp.json().get('results', [])
            for r in results:
                images.append({
                    'url': r['urls']['regular'],
                    'thumb': r['urls']['thumb'],
                    'alt': r.get('alt_description') or query,
                    'photographer': r['user']['name'],
                    'source_url': r['links']['html'],
                })
        except Exception:
            continue

    return images


def generate_palette(vibe: str) -> dict:
    prompt = PALETTE_PROMPT.format(vibe=vibe)
    return call_ollama(prompt)


def generate_moodboard(vibe: str) -> dict:
    prompt = MOODBOARD_PROMPT.format(vibe=vibe)
    data = call_ollama(prompt)

    # Fetch images using the AI-suggested queries
    queries = data.get('image_search_queries', [vibe])
    images = fetch_unsplash_images(queries)
    data['images'] = images

    return data
