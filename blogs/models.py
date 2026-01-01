from django.db import models

class Post(models.Model):
    title = models.TextField()
    content = models.TextField()
    category = models.CharField(50)
    tags = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True) # set once
    updated_at = models.DateTimeField(auto_now=True) # set on each .save()

    def __str__(self):
        return self.title