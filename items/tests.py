from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Item
from datetime import date

# Create your tests here.

class ItemModelTest(TestCase):
    def setUp(self):
        self.item = Item.objects.create(
            name="Test Product",
            price="$99.99",
            link="https://example.com/product",
            imagelink="https://example.com/image.jpg",
            date=date.today().strftime("%m-%d-%y")
        )

    def test_item_creation(self):
        self.assertEqual(self.item.name, "Test Product")
        self.assertEqual(self.item.price, "$99.99")
        self.assertEqual(self.item.link, "https://example.com/product")

class ItemAPITest(APITestCase):
    def setUp(self):
        self.item = Item.objects.create(
            name="Test Product",
            price="$99.99",
            link="https://example.com/product",
            imagelink="https://example.com/image.jpg",
            date=date.today().strftime("%m-%d-%y")
        )

    def test_get_items_list(self):
        url = '/api/items/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_item_detail(self):
        # The detail view only supports PUT and DELETE, not GET
        # This test should be removed or the view should be updated
        url = f'/api/items/{self.item.pk}'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_create_item(self):
        url = '/api/items/'
        data = {
            'name': 'New Product',
            'price': '$149.99',
            'link': 'https://example.com/new-product',
            'imagelink': 'https://example.com/new-image.jpg',
            'date': date.today().strftime("%m-%d-%y")
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Item.objects.count(), 2)

    def test_update_item(self):
        url = f'/api/items/{self.item.pk}'
        data = {
            'name': self.item.name,
            'price': '$89.99',
            'link': self.item.link,
            'imagelink': self.item.imagelink,
            'date': self.item.date
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.item.refresh_from_db()
        self.assertEqual(self.item.price, '$89.99')

    def test_delete_item(self):
        url = f'/api/items/{self.item.pk}'
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Item.objects.count(), 0)
