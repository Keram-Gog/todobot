from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Task
from .tasks import start_task
from django.utils import timezone

@receiver(post_save, sender=Task)
def schedule_notification(sender, instance: Task, **kwargs):
    msg = (f"нужно выполнить задачу \n" f"{instance.title}\n" f"{instance.description}")
    start_task.apply_async( args=[msg, instance.tg_id],  eta=instance.date_end, )