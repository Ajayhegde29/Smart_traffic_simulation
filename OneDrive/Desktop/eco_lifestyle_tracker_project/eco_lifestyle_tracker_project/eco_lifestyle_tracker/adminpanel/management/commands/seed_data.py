from django.core.management.base import BaseCommand
from adminpanel.models import Tip, Badge
from challenges.models import Challenge

class Command(BaseCommand):
    help = "Seed initial tips, badges, and challenges"

    def handle(self, *args, **kwargs):
        tips = [
            "Carry a reusable water bottle instead of buying plastic bottles.",
            "Switch off lights and fans when not in use.",
            "Use public transport or carpool whenever possible.",
            "Segregate wet and dry waste and recycle regularly.",
            "Prefer local seasonal foods to reduce transport emissions.",
            "Use cloth bags instead of plastic bags.",
        ]
        for t in tips:
            Tip.objects.get_or_create(text=t)

        badges = [
            ("Eco Beginner", 100),
            ("Green Hero", 300),
            ("Planet Protector", 700),
            ("Eco Champion", 1000),
        ]
        for name, score in badges:
            Badge.objects.get_or_create(name=name, score_required=score)

        challenges = [
            ("No-Plastic Day", "Avoid single-use plastic for the whole day.", 30),
            ("Public Transport", "Use bus/train instead of a private vehicle.", 25),
            ("Plant a Sapling", "Plant a sapling or water a plant today.", 40),
            ("Switch Off Standby", "Turn off devices from standby mode.", 15),
            ("Recycle Something", "Recycle paper/plastic/glass responsibly.", 20),
            ("Save Water", "Reduce water usage (short shower / bucket).", 15),
            ("Bring Your Own Bag", "Use a reusable bag for shopping.", 10),
        ]
        for title, desc, pts in challenges:
            Challenge.objects.get_or_create(title=title, defaults={"description": desc, "points": pts, "is_active": True})

        self.stdout.write(self.style.SUCCESS("Seeded tips, badges, and challenges."))
