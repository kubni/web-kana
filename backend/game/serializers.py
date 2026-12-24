#!/usr/bin/env python3

from rest_framework import serializers
class CheckAnswerSerializer(serializers.Serializer):
    answer = serializers.CharField(max_length=5)
    target = serializers.CharField(max_length=1)
    alphabet = serializers.ChoiceField(choices=["hiragana", "katakana"])

    
