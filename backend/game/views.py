import random
from typing import Tuple, Literal
from django.shortcuts import render
from django.http import JsonResponse  
from game.alphabets import HIRAGANA, KATAKANA, ROMAJI


# Create your views here.
def generate_hiragana(request) -> JsonResponse:
    idx = random.randrange(len(HIRAGANA)) 
    return JsonResponse({"char": HIRAGANA[idx], "index": idx})

def generate_katakana(request) -> JsonResponse:
    idx = random.randrange(len(KATAKANA)) 
    return JsonResponse({"char": KATAKANA[idx], "index": idx})

# TODO: Request field validation
def check_answer(request) -> JsonResponse:
# answer: str, target: str, alphabet: Literal["hiragana", "katakana"]

    if request.answer not in ROMAJI:
        return JsonResponse({"detail": "Answer must be known romaji."}, status=404)

    is_correct: bool = ROMAJI.index(request.answer) == (HIRAGANA.index(request.target)
                           if request.alphabet == "hiragana"
                           else KATAKANA.index(request.target))

    return JsonResponse({"correct": is_correct})
