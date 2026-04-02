import random
from datetime import date
from .models import Challenge, UserChallenge

def ensure_daily_challenges(user, day=None, count=3):
    day = day or date.today()
    existing = UserChallenge.objects.filter(user=user, date=day).count()
    if existing >= count:
        return

    active = list(Challenge.objects.filter(is_active=True))
    if not active:
        return

    random.shuffle(active)
    picked = active[:max(0, count-existing)]
    for ch in picked:
        UserChallenge.objects.get_or_create(user=user, challenge=ch, date=day)
