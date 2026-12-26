from django.contrib.auth.models import User
from django.db import models

# Running score counter for the user
class Score(models.Model):
   user = models.OneToOneField(User, on_delete=models.CASCADE) 
   score = models.PositiveIntegerField(default=0)

# Append-only log (user's history of attempts)
class AttemptHistory(models.Model):
   user = models.ForeignKey(User, on_delete=models.CASCADE)
   answer = models.CharField()
   target = models.CharField()
   alphabet = models.CharField(choices=[("hiragana", "hiragana"), ("katakana", "katakana")], default="hiragana")
   is_correct = models.BooleanField()
   timestamp = models.DateTimeField()
