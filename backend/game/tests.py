import pytest
from game.models import AttemptHistory
from scoreboard.models import Score
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

# We define a fixture so we can haev api_client as an argument to tests
# This allows us to use DRF specific things like client.credentials()
@pytest.fixture
def api_client():
    return APIClient()  


@pytest.mark.django_db
def test_create_user_success(api_client):
    response = api_client.post('/game/create-user/', {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'hellocruelworld'
    }, format='json')
    assert response.status_code == 200

@pytest.mark.django_db
def test_create_user_duplicate_username(api_client):
    User.objects.create_user(username="existing", email="old@example.com", password="pass12345")

    response = api_client.post('/game/create-user/', {
        'username': 'existing',
        'email': 'new@example.com',
        'password': 'pass54321'
    }, format='json')

    assert response.status_code == 400
    

@pytest.mark.django_db
def test_create_user_score_init(api_client):
    """
    Make sure that the newly created user has been given a zero score.
    """
    _ = api_client.post('/game/create-user/', {
        'username': 'test_init_score',
        'email': 'test@example.com',
        'password': 'hellocruelworld'
    }, format='json')
    assert Score.objects.get(user__username="test_init_score").score == 0

@pytest.mark.django_db
def test_submit_answer_score_increase(api_client):
    """
    Happy path with score increment
    """
    user = User.objects.create_user(username="user", email = "something@gmail.com", password="pass123")
    Score.objects.create(user=user, score=0)
    token = Token.objects.create(user=user)
    api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token.key}')

    _ = api_client.post('/game/submit-answer/', {
        'answer': 'ku',
        'target': 'く',
        'alphabet': 'hiragana'
    }, format='json')

    assert Score.objects.get(user__username="user").score == 1
    
@pytest.mark.django_db
def test_submit_answer_score_decrease(api_client):
    """
    Happy path with score decrement (but not when score is already 0, that is a separate edge case test)
    """
    user = User.objects.create_user(username="user", email = "something@gmail.com", password="pass123")
    Score.objects.create(user=user, score=0)
    token = Token.objects.create(user=user)
    api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token.key}')

    # Increase the score to 1
    _ = api_client.post('/game/submit-answer/', {
        'answer': 'ku',
        'target': 'く',
        'alphabet': 'hiragana'
    }, format='json')

    
    # Submit the wrong answer
    _ = api_client.post('/game/submit-answer/', {
        'answer': 'kz',
        'target': 'く',
        'alphabet': 'hiragana'
    }, format='json')

    # Test whether its at 0
    assert Score.objects.get(user__username="user").score == 0
    
@pytest.mark.django_db
def test_submit_answer_score_decrease_edgecase(api_client):
    """
    Happy path with score decrement (but not when score is already 0, that is a separate edge case test)
    """
    user = User.objects.create_user(username="user", email = "something@gmail.com", password="pass123")
    Score.objects.create(user=user, score=0)
    token = Token.objects.create(user=user)
    api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {token.key}')

    # Submit the wrong answer
    _ = api_client.post('/game/submit-answer/', {
        'answer': 'kz',
        'target': 'く',
        'alphabet': 'hiragana'
    }, format='json')

    # Test whether it went to -1 or stayed at 0
    assert Score.objects.get(user__username="user").score == 0


@pytest.mark.django_db
def test_submit_answer_history_update(api_client):
    pass
