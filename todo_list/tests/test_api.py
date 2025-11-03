import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from tasks_todo.models import Task, Tag
from django.utils import timezone
from datetime import timedelta

@pytest.mark.django_db
class TestTaskAPI:
    def setup_method(self):
        self.client = APIClient()
        self.user_id = 123

    def create_task_payload(self, title="Test Task"):
        return {
            "tg_id": self.user_id,
            "title": title,
            "description": "Описание тестовой задачи",
            "date_end": (timezone.now() + timedelta(days=1)).isoformat(),
            "tags": [{"name": "tag1"}, {"name": "tag2"}]
        }

    def test_create_task(self):
        """Создание новой задачи"""
        payload = self.create_task_payload()
        url = reverse("tasks_todo:tasks-list")
        response = self.client.post(url, payload, format="json")
        assert response.status_code == 201
        assert Task.objects.count() == 1
        task = Task.objects.first()
        assert task.title == payload["title"]
        assert task.tags.count() == 2

    def test_get_task_list_by_tg_id(self):
        """Получение задач по tg_id"""
        Task.objects.create(
            tg_id=self.user_id,
            title="Task 1",
            description="Desc",
            date_end=timezone.now() + timedelta(days=1)
        )
        url = reverse("tasks_todo:tasks-list") + f"?tg_id={self.user_id}"
        response = self.client.get(url)
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["tg_id"] == self.user_id

    def test_update_task(self):
        """Обновление задачи"""
        task = Task.objects.create(
            tg_id=self.user_id,
            title="Old Title",
            description="Desc",
            date_end=timezone.now() + timedelta(days=1)
        )
        url = reverse("tasks_todo:tasks-detail", args=[task.pk_task])
        payload = {"title": "New Title", "description": "New Desc", "tags": [{"name": "newtag"}]}
        response = self.client.put(url, payload, format="json")
        assert response.status_code == 200
        task.refresh_from_db()
        assert task.title == "New Title"
        assert task.tags.filter(name="newtag").exists()

    def test_delete_task(self):
        """Удаление задачи"""
        task = Task.objects.create(
            tg_id=self.user_id,
            title="To delete",
            description="Desc",
            date_end=timezone.now() + timedelta(days=1)
        )
        url = reverse("tasks_todo:tasks-detail", args=[task.pk_task])
        response = self.client.delete(url)
        assert response.status_code == 204
        assert Task.objects.count() == 0


@pytest.mark.django_db
class TestTagAPI:
    def setup_method(self):
        self.client = APIClient()

    def test_create_tag(self):
        """Создание тега через модель"""
        tag = Tag.objects.create(name="tag_test")
        assert tag.pk_tag == "tag_test_pk"
        assert Tag.objects.count() == 1

    def test_get_tag_list(self):
        """Получение списка тегов"""
        Tag.objects.create(name="tag1")
        Tag.objects.create(name="tag2")
        url = reverse("tasks_todo:tags-list")
        response = self.client.get(url)
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert data[0]["name"] == "tag1"
