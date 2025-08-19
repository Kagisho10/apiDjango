from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
import pytest
from django.contrib.auth.models import User
from items.models import Item

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def user(db):
    return User.objects.create_user(username="testuser", password="testpass")

@pytest.mark.django_db
def test_create_item(api_client, user):
    api_client.force_authenticate(user=user)
    url = reverse('item-list')  # <--- inside the test, not at top level
    data = {"name": "Pytest Item", "description": "Desc"}
    response = api_client.post(url, data, format="json")
    assert response.status_code == status.HTTP_201_CREATED
    assert Item.objects.count() == 1 # pylint: disable=no-member
    assert Item.objects.first().name == "Pytest Item" # pylint: disable=no-member

@pytest.mark.django_db
def test_list_items(api_client, user):
    Item.objects.create(name="Existing Item", description="Desc") # pylint: disable=no-member
    api_client.force_authenticate(user=user)
    url = reverse('item-list')  # <--- inside the test, not at top level
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1
