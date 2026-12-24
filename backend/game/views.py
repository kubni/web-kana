import random
from typing import Tuple, Literal
from rest_framework.decorators import api_view
from rest_framework.response import Response
from game.alphabets import HIRAGANA, KATAKANA, ROMAJI
from game.serializers import CheckAnswerSerializer
from drf_spectacular.utils import extend_schema

# Create your views here.
@api_view(["GET"])
def generate_hiragana(request) -> Response:
    idx = random.randrange(len(HIRAGANA)) 
    return Response({"char": HIRAGANA[idx], "index": idx})

@api_view(["GET"])
def generate_katakana(request) -> Response:
    idx = random.randrange(len(KATAKANA)) 
    return Response({"char": KATAKANA[idx], "index": idx})

@extend_schema(request=CheckAnswerSerializer)
@api_view(["POST"])
def check_answer(request) -> Response:
    ser = CheckAnswerSerializer(data=request.data)
    ser.is_valid(raise_exception=True)
    if ser.validated_data["answer"] not in ROMAJI:
        return Response({"detail": "Answer must be known romaji."}, status=404)

    is_correct: bool = ROMAJI.index(ser.validated_data["answer"]) == (HIRAGANA.index(ser.validated_data["target"])
                           if ser.validated_data["alphabet"] == "hiragana"
                           else KATAKANA.index(ser.validated_data["target"]))

    return Response({"correct": is_correct})
