from django.db import models
from django.contrib.auth.models import User

class Hospital(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # one hospital per user
    name = models.CharField(max_length=200)
    address = models.TextField()
    city = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    services = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)   # ✅ automatically set
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.city})"