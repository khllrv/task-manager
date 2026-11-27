from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Task

class TaskTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username='user1', password='password123')
        self.user2 = User.objects.create_user(username='user2', password='password123')
        self.task1 = Task.objects.create(owner=self.user1, title='Task 1')

    def test_redirect_if_not_logged_in(self):
        response = self.client.get(reverse('tasks:list'))
        self.assertRedirects(response, '/accounts/login/?next=/tasks/')

    def test_task_isolation(self):
        self.client.login(username='user2', password='password123')
        response = self.client.get(reverse('tasks:list'))
        self.assertNotContains(response, 'Task 1')

    def test_pagination(self):
        for i in range(6):
            Task.objects.create(owner=self.user1, title=f'Task {i}')
        self.client.login(username='user1', password='password123')
        response = self.client.get(reverse('tasks:list'))
        self.assertEqual(len(response.context['tasks']), 5)

    def test_create_task(self):
        self.client.login(username='user1', password='password123')
        response = self.client.post(reverse('tasks:create'), {'title': 'New Task', 'status': 'todo'})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Task.objects.filter(title='New Task', owner=self.user1).exists())

    def test_invalid_form(self):
        self.client.login(username='user1', password='password123')
        response = self.client.post(reverse('tasks:create'), {'title': '', 'status': 'invalid'})
        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        self.assertIn('title', form.errors)
        self.assertIn('status', form.errors)

    def test_cannot_edit_foreign_task(self):
        self.client.login(username='user2', password='password123')
        response = self.client.get(reverse('tasks:update', kwargs={'pk': self.task1.pk}))
        self.assertEqual(response.status_code, 404)