#!/usr/bin/env python3

from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()
    ingredient_text = ingredients.lower()

    for ingredient in allowed:
        if ingredient in ingredient_text:
            return f"{ingredients} - VALID"

    return f"{ingredients} - INVALID"
