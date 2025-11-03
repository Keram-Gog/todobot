import pytest
from django.utils import timezone
from tasks_todo.models import Task
from tasks_todo.tasks import start_task
from unittest.mock import patch
from datetime import timedelta

@pytest.mark.django_db
class TestSignalsAndTasks:

    @patch("tasks_todo.tasks.Bot.send_message")
    def test_start_task_sends_message(self, mock_send):
        """Проверяем, что Celery задача отправляет сообщение в Telegram"""
        msg = "Test message"
        tg_id = 12345
        start_task(msg, tg_id)  # вызываем синхронно
        mock_send.assert_called_once_with(tg_id, msg)

    @patch("tasks_todo.tasks.start_task.apply_async")
    def test_schedule_notification_signal(self, mock_apply):
        """Проверяем, что сигнал post_save планирует задачу"""
        task = Task.objects.create(
            tg_id=111,
            title="Test Task",
            description="Desc",
            date_end=timezone.now() + timedelta(minutes=5)
        )
        assert mock_apply.call_count == 1
        # проверяем, что аргументы содержат сообщение и tg_id
        args, kwargs = mock_apply.call_args
        assert task.title in args[0]
        assert task.description in args[0]
        assert args[1]["args"][1] == task.tg_id
