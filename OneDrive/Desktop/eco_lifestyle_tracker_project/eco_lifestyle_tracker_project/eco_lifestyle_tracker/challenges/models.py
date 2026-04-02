from django.db import models
from django.contrib.auth.models import User

class Challenge(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    points = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class UserChallenge(models.Model):
    STATUS_CHOICES = [("pending", "Pending"), ("completed", "Completed")]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_challenges")
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="pending")
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "challenge", "date")
        ordering = ["-date"]

    def __str__(self):
        return f"{self.user.username} - {self.challenge.title} ({self.date})"
