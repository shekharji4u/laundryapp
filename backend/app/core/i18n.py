import json
from pathlib import Path
from typing import Dict
from fastapi import Request

# Load Locales
LOCALES_DIR = Path(__file__).resolve().parent.parent / "locales"
translations: Dict[str, Dict[str, str]] = {}

def load_translations() -> None:
    """
    Load translation files from the locales directory into memory.
    Supports 'en' (English) and 'hi' (Hindi).
    """
    for lang in ["en", "hi"]:
        file_path = LOCALES_DIR / f"{lang}.json"
        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as f:
                translations[lang] = json.load(f)

def get_translation(key: str, lang: str = "en") -> str:
    """
    Retrieve the translation for a given key in the specified language.
    If the key is not found, return the key itself.
    If the language is not supported, default to English.
    
    Args:
        key (str): The translation key.
        lang (str): The language code (e.g., 'en', 'hi').

    Returns:
        str: The translated string.
    """
    if lang not in translations:
        lang = "en"
    return translations.get(lang, {}).get(key, key)

async def get_locale(request: Request) -> str:
    """
    Extract language preference from the Accept-Language header.
    Defaults to 'en' if no header is present or language is not supported.
    """
    accept_language = request.headers.get("Accept-Language", "en")
    lang = accept_language.split(",")[0].strip()[:2]  # Extract 'en' from 'en-US'
    if lang not in translations:
        return "en"
    return lang

# Initial Load
load_translations()
