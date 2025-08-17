

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class InferenceJob(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    image = models.ImageField(upload_to="uploads/%Y/%m/%d/")
    pred_class = models.CharField(max_length=64, blank=True)
    confidence = models.FloatField(null=True, blank=True)
    model_version = models.CharField(max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pk} - {self.pred_class or 'pending'}"