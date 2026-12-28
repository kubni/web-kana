#!/usr/bin/env python3

from scoreboard.models import Score
def update_score(user, is_correct):
    """
    Grabs the old user score and updates it based on whether or not the answer was correct
    """
    score_row = Score.objects.get(user=user)
    score_row.score = score_row.score + 1 if is_correct else max(0, score_row.score - 1)
    score_row.save()

