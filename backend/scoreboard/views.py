from game.views import BearerTokenAuthentication
from scoreboard.serializers import ScoreSerializer
from scoreboard.models import Score
from scoreboard.serializers import GetLeaderboardSerializer, GetPersonalLeaderboardSerializer
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema
from rest_framework.response import Response
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import render

@extend_schema(request=GetLeaderboardSerializer, responses={200: OpenApiTypes.OBJECT})
@api_view(["POST"])
def get_leaderboard(request) -> Response:
    ser = GetLeaderboardSerializer(data=request.data)
    ser.is_valid(raise_exception=True)
    order, limit = ser.validated_data["order"], ser.validated_data["limit"]

    scores = Score.objects.all().order_by('score' if order == 'asc' else '-score')[:limit]

    # We use the ScoreSerializer to turn a QuerySet
    # into a list of {'username': X, 'score': Y} dicts, automatically
    scores_data = ScoreSerializer(scores, many=True).data

    # Lastly, we compute the rank of each player-score entry
    # We must check the order: if its asc we must go through them in reverse
    for i, entry in enumerate(scores_data if order == 'desc' else scores_data[::-1] , start=1):
        entry['rank'] = i
        
    return Response({"leaderboard": scores_data})



@extend_schema(request=GetPersonalLeaderboardSerializer, responses={200: OpenApiTypes.OBJECT})
@api_view(["POST"])
@authentication_classes([BearerTokenAuthentication])
@permission_classes([IsAuthenticated])
def get_personal_leaderboard(request) -> Response:
    """
    Calculate a leaderboard "window", an excerpt of the global leaderboard,
    with `near` players above and `near` players below the current user.
    Additionally, all of them should have their global ranks shown.
    """
    ser = GetPersonalLeaderboardSerializer(data=request.data)
    ser.is_valid(raise_exception=True)
    near_count = ser.validated_data["near"]

    user_score_row = Score.objects.get(user=request.user)
    
    # We use players above the current user in order to get the current user's rank,
    # as well as the actualy `near` amount of them that will get included in the window. 
    players_above = Score.objects.filter(score__gt=user_score_row.score)
    near_players_above = players_above.order_by('-score')[:near_count]
    near_players_below = Score.objects.filter(score__lt=user_score_row.score).order_by('score')[:near_count]
    
    # Serialize the QuerySets into lists of dicts
    serialized_players_above = ScoreSerializer(near_players_above, many=True).data
    serialized_user = ScoreSerializer(user_score_row).data
    serialized_players_below =  ScoreSerializer(near_players_below, many=True).data

    # Calculate the GLOBAL ranks of all players in the window
    n_players_above = players_above.count()
    user_global_rank = n_players_above + 1
    ranks_above = list(range(user_global_rank - len(near_players_above), user_global_rank))
    ranks_below = list(range(user_global_rank + 1, user_global_rank + 1 + len(near_players_below)))

    for entry, rank in zip(serialized_players_above, ranks_above):
        entry['rank'] = rank

    for entry, rank in zip(serialized_players_below, ranks_below):
        entry['rank'] = rank

    serialized_user['rank'] = user_global_rank
    
    return Response({"leaderboard_window": serialized_players_above + [serialized_user] + serialized_players_below})
    


# FIXME: Not returning good players
