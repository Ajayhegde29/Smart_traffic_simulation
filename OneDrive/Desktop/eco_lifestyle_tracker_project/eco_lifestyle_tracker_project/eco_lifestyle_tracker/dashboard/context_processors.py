from datetime import date
from challenges.models import UserChallenge

def sidebar_counts(request):
    if not getattr(request, "user", None) or not request.user.is_authenticated:
        return {}
    today = date.today()
    pending = UserChallenge.objects.filter(user=request.user, date=today, status="pending").count()
    return {"sidebar_today_pending": pending}
