import random
from datetime import datetime, UTC
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from typing import Tuple, Literal
from game.alphabets import HIRAGANA, KATAKANA, ROMAJI
from game.serializers import CreateUserSerializer, SubmitAnswerSerializer
from game.models import AttemptHistory
from game.utils import check_answer
from scoreboard.models import Score
from scoreboard.services import update_score
from drf_spectacular.utils import extend_schema
from drf_spectacular.types import OpenApiTypes
from django.contrib.auth.models import User
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.authentication import TokenAuthentication

"""
 NOTE: We subclass TokenAuthentication, as per drf-spectacular maintainer's advice,
       in order to make keyword be 'Bearer' instead of 'Token',
       so that Authorize button on /docs automatically prepends the token key with it. 
"""
class BearerTokenAuthentication(TokenAuthentication):
    keyword = 'Bearer'

@extend_schema(request=None, responses={200: OpenApiTypes.OBJECT})
@api_view(["GET"])
def generate_hiragana(request) -> Response:
    idx = random.randrange(len(HIRAGANA)) 
    return Response({"char": HIRAGANA[idx], "index": idx})

@extend_schema(request=None, responses={200: OpenApiTypes.OBJECT})
@api_view(["GET"])
def generate_katakana(request) -> Response:
    idx = random.randrange(len(KATAKANA)) 
    return Response({"char": KATAKANA[idx], "index": idx})

@extend_schema(request=SubmitAnswerSerializer, responses={200: OpenApiTypes.OBJECT}) 
@api_view(["POST"])
@authentication_classes([BearerTokenAuthentication])
@permission_classes([IsAuthenticated])
def submit_answer(request) -> Response:
    ser = SubmitAnswerSerializer(data=request.data)
    ser.is_valid(raise_exception=True)

    answer, target, alphabet = ser.validated_data["answer"], ser.validated_data["target"], ser.validated_data["alphabet"]
    is_correct = check_answer(answer=answer, target=target, alphabet=alphabet)
    
    # Update the user's score
    update_score(user=request.user, is_correct=is_correct)
      
    # Append to history
    AttemptHistory.objects.create(user=request.user, answer=answer, target=target, alphabet=alphabet, timestamp=datetime.now(UTC), is_correct=is_correct)
    
    return Response({"message": "Answer submitted successfully."}, status=200)


# TODO: Email verification
@extend_schema(request=CreateUserSerializer, responses={200: OpenApiTypes.OBJECT})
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

    # Create initial Score row for this user
    Score.objects.create(user=user)
    
    # Generate the token
    token = Token.objects.create(user=user)

    return Response({"token": token.key})
    
