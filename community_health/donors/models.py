from django.db import models
from django.contrib.auth.models import User

class BloodDonor(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="donor_profile",
        null=False,   # make sure it's required
        blank=False
    )
    name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5)
    location = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.blood_group})"


