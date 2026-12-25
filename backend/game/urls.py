#!/usr/bin/env python3

from django.contrib import admin
from django.urls import path, include
from game import views

urlpatterns = [
    path('generate-hiragana', views.generate_hiragana, name='generate-hiragana'),
    path('generate-katakana', views.generate_katakana, name='generate-katakana'),
    # path('check-answer', views.check_answer, name='check-answer'),
    path('submit-answer', views.submit_answer, name='submit-answer')
]
