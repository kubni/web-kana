#!/usr/bin/env python3
from game.alphabets import ROMAJI, HIRAGANA, KATAKANA
from typing import Literal
from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        response.data["status_code"] = response.status_code

def check_answer(answer: str, target: str, alphabet: Literal["hiragana", "katakana"]) -> bool:
    if answer not in ROMAJI:
        return False

    is_correct: bool = ROMAJI.index(answer) == (HIRAGANA.index(target)
                           if alphabet == "hiragana"
                           else KATAKANA.index(target))
    return is_correct 

