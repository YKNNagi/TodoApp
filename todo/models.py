from django.db import models

class Todo(models.Model):
    title = models.CharField(max_length=200)
    priority = models.CharField(max_length=10)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)