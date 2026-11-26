#!/usr/bin/env python3


def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    allowed = light_spell_allowed_ingredients()
    ingredient_text = ingredients.lower()

    for ingredient in allowed:
        if ingredient in ingredient_text:
            return f"{ingredients} - VALID"

    return f"{ingredients} - INVALID"
