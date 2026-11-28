from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Item

class ItemAPITestCase (TestCase):
    def setUp(self):
        self.client = APIClient()
        self.item = Item.objects.create(name="Laptop", description="Acer")

    def test_list_item(self):
        response = self.client.get(f"/api/items/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_create_item(self):
        data = {"name": "phone", "description": "iphone duo"}
        response = self.client.post("/api/items/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['name'], 'phone')

    def test_retrive_item(self):
        response = self.client.get(f"/api/items/{self.item.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Laptop')

    def test_update_item(self):
        data = {"name": "laptop pro", "description": "macbook m5"}
        response = self.client.put(f"/api/items/{self.item.id}/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'laptop pro')

    def test_delete_item(self):
        response = self.client.delete(f"/api/items/{self.item.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Item.objects.count(), 0)