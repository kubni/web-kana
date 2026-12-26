from rest_framework import serializers

class CreateUserSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=25)
    email = serializers.EmailField()
    password = serializers.CharField()
    
class SubmitAnswerSerializer(serializers.Serializer):
    answer = serializers.CharField()
    target = serializers.CharField()
    alphabet = serializers.ChoiceField(["hiragana", "katakana"])
