from django.db import models

class Tip(models.Model):
    text = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text[:40]

class Badge(models.Model):
    name = models.CharField(max_length=80)
    score_required = models.PositiveIntegerField()

    class Meta:
        ordering = ["score_required"]

    def __str__(self):
        return f"{self.name} ({self.score_required})"
