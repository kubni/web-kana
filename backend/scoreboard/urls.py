#!/usr/bin/env python3

from django.contrib import admin
from django.urls import path, include
from scoreboard import views

urlpatterns = [
    path('get-leaderboard/', views.get_leaderboard, name='get-leaderboard'),
    path('get-personal-leaderboard/', views.get_personal_leaderboard, name='get-leaderboard')
]
