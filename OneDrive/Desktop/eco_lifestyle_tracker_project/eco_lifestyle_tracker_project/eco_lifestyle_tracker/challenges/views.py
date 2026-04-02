from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Count

from .models import UserChallenge
from .services import ensure_daily_challenges

@login_required
def challenges_home(request):
    today = date.today()
    ensure_daily_challenges(request.user, today, count=3)

    qs = UserChallenge.objects.filter(user=request.user, date=today).select_related("challenge")
    completed = qs.filter(status="completed").count()
    total = qs.count()
    return render(request, "challenges/challenges_home.html", {"items": qs, "completed": completed, "total": total, "today": today})

@login_required
def complete_challenge(request, uc_id):
    uc = get_object_or_404(UserChallenge, id=uc_id, user=request.user)
    if uc.status != "completed":
        uc.status = "completed"
        uc.completed_at = timezone.now()
        uc.save()
        request.user.profile.green_score += uc.challenge.points
        request.user.profile.save()
        messages.success(request, f"Challenge completed! +{uc.challenge.points} points.")
    return redirect("/challenges/")

@login_required
def reset_today(request):
    today = date.today()
    UserChallenge.objects.filter(user=request.user, date=today).update(status="pending", completed_at=None)
    messages.info(request, "Today's challenges reset.")
    return redirect("/challenges/")
