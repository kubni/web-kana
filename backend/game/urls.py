#!/usr/bin/env python3

from django.contrib import admin
from django.urls import path, include
from game import views

urlpatterns = [
    path('generate-hiragana/', views.generate_hiragana, name='generate-hiragana'),
    path('generate-katakana/', views.generate_katakana, name='generate-katakana'),
    path('submit-answer/', views.submit_answer, name='submit-answer'),
    path('create-user/', views.create_user, name='create-user')
]
