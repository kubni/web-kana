#!/usr/bin/env python3
from rest_framework import serializers

class GetLeaderboardSerializer(serializers.Serializer):
    """
    Used to display top or bottom limit players
    """
    order = serializers.ChoiceField(["asc", "desc"])
    limit = serializers.IntegerField(min_value=1, max_value=100, default=10)

class GetPersonalLeaderboardSerializer(serializers.Serializer):
    """
    Used to display leaderboard with the user in the middle,
    and ``near`` users above, as well as ``near`` users below him. 

    The user will be taken from request.user, which is populated by TokenAuthentication.
    """
    near = serializers.IntegerField(min_value=1, max_value=51, default=11)

class ScoreSerializer(serializers.Serializer):
    username = serializers.CharField(source='user.username')
    score = serializers.IntegerField()   
    
    
