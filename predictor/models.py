from django.db import models
from django.contrib.auth.models import User

class PredictionHistory(models.Model):
    user          = models.ForeignKey(User, on_delete=models.CASCADE)
    result        = models.CharField(max_length=20)
    best_model    = models.CharField(max_length=50)
    best_accuracy = models.FloatField()
    created_at    = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.result} ({self.created_at:%d %b %Y})"
