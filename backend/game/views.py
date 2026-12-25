import random
from typing import Tuple, Literal
from game.alphabets import HIRAGANA, KATAKANA, ROMAJI
from game.serializers import CheckAnswerSerializer
from drf_spectacular.utils import extend_schema
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User

# Create your views here.
@api_view(["GET"])
def generate_hiragana(request) -> Response:
    idx = random.randrange(len(HIRAGANA)) 
    return Response({"char": HIRAGANA[idx], "index": idx})

@api_view(["GET"])
def generate_katakana(request) -> Response:
    idx = random.randrange(len(KATAKANA)) 
    return Response({"char": KATAKANA[idx], "index": idx})

# TODO: Move to utils
def _check_answer(answer: str, target: str, alphabet: Literal["hiragana", "katakana"]) -> Response:
    if answer not in ROMAJI:
        return Response({"detail": "Answer must be known romaji."}, status=404)

    is_correct: bool = ROMAJI.index(answer) == (HIRAGANA.index(target)
                           if alphabet == "hiragana"
                           else KATAKANA.index(target))

    return Response({"correct": is_correct})


# TODO: @extend_schema(request=SubmitAnswerSerializer)
@api_view(["POST"])
def submit_answer(request) -> Response:
    pass


@api_view(["POST"])
def create_user(request) -> Response:
    token = Token.objects.create(user=...)
    pass
