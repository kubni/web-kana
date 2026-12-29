from django.contrib.auth.models import User
from django.db import models

# Running score counter for the user
class Score(models.Model):
   user = models.OneToOneField(User, on_delete=models.CASCADE) 
   score = models.PositiveIntegerField(default=0, db_index=True)
   
