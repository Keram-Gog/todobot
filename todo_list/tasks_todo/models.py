import hashlib
from django.db import models
from django.utils import timezone


class Tag(models.Model):
    pk_tag = models.CharField(max_length=100, primary_key=True)
    name = models.CharField(max_length=50, verbose_name="Тег")

    def save(self, *args, **kwargs):
        if not self.pk_tag:
            self.pk_tag = f"{self.name}_pk"
        super().save(*args, **kwargs)


class Task(models.Model):
    pk_task = models.CharField(max_length=100, primary_key=True)
    tg_id = models.IntegerField(verbose_name="ID пользователя в телеграмме")
    title = models.CharField(max_length=200, verbose_name="Заголовок задачи")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Время создания")
    description = models.TextField(max_length=350, verbose_name="Описание задачи")
    date_end = models.DateTimeField(verbose_name="Дата исполнения")
    tags = models.ManyToManyField(Tag, related_name="tasks", verbose_name="Теги")

    def save(self, *args, **kwargs):
        if not self.pk_task:
            # Формируем временную метку
            timestamp = timezone.now().strftime("%Y%m%d%H%M%S%f")
            
            # Берем хэш от поля title 
            hash_object = hashlib.sha256(self.title.encode())
            short_hash = hash_object.hexdigest()[:8]  # берем первые 8 символов для компактности

            # Собираем pk_task: timestamp + hash
            self.pk_task = f"{timestamp}_{short_hash}"

        super().save(*args, **kwargs)
# from django.db import models
# from django.utils import timezone


# class Tag(models.Model):
#     pk_tag = models.CharField(primary_key=True)
#     name = models.CharField(max_length=50, verbose_name="Тег")

#     def save(self, *args, **kwargs):
#         if not self.pk_tag:
#             self.pk_tag = f"{self.name}_pk"
#         super().save(*args, **kwargs)


# class Task(models.Model):
#     pk_task = models.CharField(primary_key=True)
#     tg_id = models.IntegerField(verbose_name="ID пользователя в телеграмме")
#     title = models.CharField(max_length=200, verbose_name="Заголовок задачи")
#     created_at = models.DateTimeField(default=timezone.now, verbose_name="Время создания")
#     description = models.TextField(max_length=350, verbose_name="Описание задачи")
#     date_end = models.DateTimeField(verbose_name="Дата исполнения")

#     tags = models.ManyToManyField(Tag, related_name="tags", verbose_name="Теги")

#     def save(self, *args, **kwargs):
#         if not self.pk_task:
#             formated_date = timezone.now().strftime("%Y-%m-%d_%H:%M")
#             self.pk_task = f"{self.tg_id}_{formated_date}"
#         super().save(*args, **kwargs)
