from datetime import date, timedelta
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Avg, Sum, Count
from carbon.models import CarbonLog
from challenges.models import UserChallenge
from challenges.services import ensure_daily_challenges
from adminpanel.models import Tip, Badge

@login_required
def home(request):
    ensure_daily_challenges(request.user, date.today(), count=3)

    score = request.user.profile.green_score
    badge = Badge.objects.filter(score_required__lte=score).order_by("-score_required").first()

    last7 = [date.today() - timedelta(days=i) for i in range(6, -1, -1)]
    logs = CarbonLog.objects.filter(user=request.user, date__gte=last7[0]).order_by("date")
    co2_map = {l.date: float(l.co2_value) for l in logs}

    chart_labels = [d.strftime("%a") for d in last7]
    chart_values = [co2_map.get(d, 0) for d in last7]

    today_qs = UserChallenge.objects.filter(user=request.user, date=date.today()).select_related("challenge")
    completed_today = today_qs.filter(status="completed").count()
    total_today = today_qs.count()

    tips = Tip.objects.filter(is_active=True).order_by("-created_at")[:5]
    avg_co2 = CarbonLog.objects.filter(user=request.user).aggregate(avg=Avg("co2_value"))["avg"] or 0

    return render(request, "dashboard/home.html", {
        "score": score,
        "badge": badge,
        "chart_labels": chart_labels,
        "chart_values": chart_values,
        "completed_today": completed_today,
        "total_today": total_today,
        "avg_co2": round(avg_co2, 2),
        "tips": tips,
    })

@login_required
def tips_badges(request):
    tips = Tip.objects.filter(is_active=True).order_by("-created_at")
    badges = Badge.objects.all().order_by("score_required")
    score = request.user.profile.green_score
    current_badge = Badge.objects.filter(score_required__lte=score).order_by("-score_required").first()
    next_badge = Badge.objects.filter(score_required__gt=score).order_by("score_required").first()
    return render(request, "dashboard/tips_badges.html", {"tips": tips, "badges": badges, "current_badge": current_badge, "next_badge": next_badge, "score": score})

@login_required
def reports(request):
    logs = CarbonLog.objects.filter(user=request.user)[:60]
    # monthly average chart
    # For simplicity (student friendly), show last 30 logs in chart
    last = list(reversed(list(CarbonLog.objects.filter(user=request.user).order_by("-date")[:30])))
    labels = [l.date.strftime("%d %b") for l in last]
    values = [float(l.co2_value) for l in last]
    return render(request, "dashboard/reports.html", {"logs": logs, "labels": labels, "values": values})
