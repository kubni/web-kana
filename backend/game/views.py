from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
import random
from typing import Tuple, Literal
from game.alphabets import HIRAGANA, KATAKANA, ROMAJI
from game.serializers import CreateUserSerializer
from drf_spectacular.utils import extend_schema
from rest_framework.decorators import api_view, authentication_classes, permission_classes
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


# @extend_schema(request=SubmitAnswerSerializer) TODO
@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def submit_answer(request) -> Response:
    pass


# TODO: Email verification
@extend_schema(request=CreateUserSerializer)
@api_view(["POST"])
def create_user(request) -> Response:
    """
    This should hopefully create a new user properly and generate a Token for it,
    which will be used for token authentication.
    """
    # Request validation
    ser = CreateUserSerializer(data=request.data)
    ser.is_valid(raise_exception=True)
    
    # Check whether the username is duplicated
    is_duplicate_username = User.objects.filter(username=ser.validated_data["username"]).exists()

    if is_duplicate_username:
        # We return a DRF serializer-style errors (a list of possible errors for the given username)
        return Response({"username": ["An user with that username already exists."]}, status=400)
    
    user = User.objects.create_user(ser.validated_data["username"], ser.validated_data["email"], ser.validated_data["password"])
    token = Token.objects.create(user=user)

    return Response({"token": token.key})
    
