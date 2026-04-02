from django.db import models
from django.contrib.auth.models import User

class CarbonLog(models.Model):
    TRANSPORT_CHOICES = [
        ("walk", "Walk"),
        ("bike", "Bike"),
        ("bus", "Bus"),
        ("car", "Car"),
        ("auto", "Auto/Taxi"),
        ("train", "Train/Metro"),
    ]
    WASTE_CHOICES = [
        ("low", "Low (recycle / minimal waste)"),
        ("medium", "Medium"),
        ("high", "High (plastic / frequent waste)"),
    ]
    FOOD_CHOICES = [
        ("veg", "Vegetarian"),
        ("mixed", "Mixed"),
        ("nonveg", "Non-Vegetarian"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="carbon_logs")
    date = models.DateField()
    transport_mode = models.CharField(max_length=20, choices=TRANSPORT_CHOICES)
    transport_km = models.FloatField(default=0)
    electricity_units = models.FloatField(default=0)
    waste_level = models.CharField(max_length=10, choices=WASTE_CHOICES)
    food_type = models.CharField(max_length=10, choices=FOOD_CHOICES)
    co2_value = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return f"{self.user.username} {self.date} CO2={self.co2_value:.2f}"
