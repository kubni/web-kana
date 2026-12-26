import pytest
from game.models import Score, AttemptHistory
from django.contrib.auth.models import User

@pytest.mark.django_db
def test_create_user_success(client):
    response = client.post('/game/create-user/', {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'hellocruelworld'
    }, format='json')
    assert response.status_code == 200

@pytest.mark.django_db
def test_create_user_score_init(client):
    pass

    
@pytest.mark.django_db
def test_create_user_duplicate_username(client):
    User.objects.create_user(username="existing", email="old@example.com", password="pass12345")

    response = client.post('/game/create-user/', {
        'username': 'existing',
        'email': 'new@example.com',
        'password': 'pass54321'
    }, format='json')

    assert response.status_code == 400


