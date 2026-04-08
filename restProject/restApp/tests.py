from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from restApp.models import Snippet


class SnippetAuthenticationTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')

    def test_unauthenticated_read_access(self):
        """Unauthenticated users can read user list"""
        response = self.client.get('/users/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_read_snippets_list(self):
        """All users can read snippet list"""
        response = self.client.get('/snippets/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_authenticated_snippet_owner_retrieval(self):
        """Authenticated users can retrieve snippets they own"""
        snippet = Snippet.objects.create(
            title='Original',
            code='code',
            language='python',
            owner=self.user
        )
        self.client.force_authenticate(user=self.user)
        response = self.client.get(f'/snippets/{snippet.pk}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_authenticated_update_own_snippet(self):
        """Authenticated users can update their own snippets"""
        snippet = Snippet.objects.create(
            title='Original',
            code='code',
            language='python',
            owner=self.user
        )
        self.client.force_authenticate(user=self.user)
        data = {
            'title': 'Updated',
            'code': 'updated code',
            'language': 'python',
            'linenos': False,
            'style': 'friendly'
        }
        response = self.client.put(f'/snippets/{snippet.pk}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_authenticated_delete_own_snippet(self):
        """Authenticated users can delete their own snippets"""
        snippet = Snippet.objects.create(
            title='Original',
            code='code',
            language='python',
            owner=self.user
        )
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f'/snippets/{snippet.pk}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
