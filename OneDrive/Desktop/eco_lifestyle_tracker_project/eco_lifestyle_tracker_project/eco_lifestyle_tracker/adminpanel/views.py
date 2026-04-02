from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count, Sum, Avg
from django.utils import timezone
from datetime import timedelta

from .decorators import staff_required
from .models import Tip, Badge
from challenges.models import Challenge, UserChallenge
from carbon.models import CarbonLog
from accounts.models import Profile
from .forms import TipForm, BadgeForm, ChallengeForm


def admin_login(request):
    """Admin-only login page — no register, staff only."""
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("/adminpanel/")

    error = ""
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect("/adminpanel/")
        elif user is not None:
            error = "You do not have admin access."
        else:
            error = "Invalid username or password."

    return render(request, "adminpanel/admin_login.html", {"error": error})


def admin_logout(request):
    logout(request)
    messages.info(request, "Logged out from admin panel.")
    return redirect("/adminpanel/login/")


@staff_required
def admin_home(request):
    today = timezone.localdate()
    seven_days_ago = today - timedelta(days=7)

    total_users = User.objects.count()
    total_logs = CarbonLog.objects.count()
    active_challenges = Challenge.objects.filter(is_active=True).count()
    total_tips = Tip.objects.filter(is_active=True).count()

    new_users_week = User.objects.filter(date_joined__date__gte=seven_days_ago).count()
    logs_week = CarbonLog.objects.filter(date__gte=seven_days_ago).count()
    challenges_completed = UserChallenge.objects.filter(status="completed").count()
    avg_co2 = CarbonLog.objects.aggregate(avg=Avg("co2_value"))["avg"] or 0

    # Last 7 days log counts for chart
    chart_labels = []
    chart_data = []
    for i in range(6, -1, -1):
        d = today - timedelta(days=i)
        chart_labels.append(d.strftime("%b %d"))
        chart_data.append(CarbonLog.objects.filter(date=d).count())

    # Top users by green score
    top_users = Profile.objects.select_related("user").order_by("-green_score")[:5]

    # Recent users
    users = (
        User.objects.annotate(
            logs=Count("carbon_logs"),
            ch=Count("user_challenges"),
        )
        .order_by("-date_joined")[:10]
    )

    return render(request, "adminpanel/home.html", {
        "users": users,
        "total_users": total_users,
        "total_logs": total_logs,
        "active_challenges": active_challenges,
        "total_tips": total_tips,
        "new_users_week": new_users_week,
        "logs_week": logs_week,
        "challenges_completed": challenges_completed,
        "avg_co2": round(avg_co2, 1),
        "chart_labels": chart_labels,
        "chart_data": chart_data,
        "top_users": top_users,
    })


@staff_required
def user_detail(request, user_id):
    u = get_object_or_404(User, id=user_id)
    logs = CarbonLog.objects.filter(user=u)[:20]
    challenges = UserChallenge.objects.filter(user=u).select_related("challenge")[:20]
    profile = getattr(u, "profile", None)
    return render(request, "adminpanel/user_detail.html", {
        "profile_user": u,
        "profile": profile,
        "logs": logs,
        "challenges": challenges,
    })


@staff_required
def toggle_staff(request, user_id):
    if request.method == "POST":
        u = get_object_or_404(User, id=user_id)
        if u == request.user:
            messages.warning(request, "You cannot change your own staff status.")
        else:
            u.is_staff = not u.is_staff
            u.save()
            status = "admin" if u.is_staff else "regular user"
            messages.success(request, f"{u.username} is now a {status}.")
    return redirect("/adminpanel/")


@staff_required
def tips_list(request):
    tips = Tip.objects.order_by("-created_at")
    return render(request, "adminpanel/tips_list.html", {"tips": tips})

@staff_required
def tip_create(request):
    form = TipForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Tip added.")
        return redirect("/adminpanel/tips/")
    return render(request, "adminpanel/form.html", {"form": form, "title": "Add Tip"})

@staff_required
def tip_edit(request, tip_id):
    obj = get_object_or_404(Tip, id=tip_id)
    form = TipForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Tip updated.")
        return redirect("/adminpanel/tips/")
    return render(request, "adminpanel/form.html", {"form": form, "title": "Edit Tip"})

@staff_required
def tip_delete(request, tip_id):
    if request.method == "POST":
        obj = get_object_or_404(Tip, id=tip_id)
        obj.delete()
        messages.success(request, "Tip deleted.")
    return redirect("/adminpanel/tips/")

@staff_required
def badges_list(request):
    badges = Badge.objects.order_by("score_required")
    return render(request, "adminpanel/badges_list.html", {"badges": badges})

@staff_required
def badge_create(request):
    form = BadgeForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Badge added.")
        return redirect("/adminpanel/badges/")
    return render(request, "adminpanel/form.html", {"form": form, "title": "Add Badge"})

@staff_required
def badge_edit(request, badge_id):
    obj = get_object_or_404(Badge, id=badge_id)
    form = BadgeForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Badge updated.")
        return redirect("/adminpanel/badges/")
    return render(request, "adminpanel/form.html", {"form": form, "title": "Edit Badge"})

@staff_required
def badge_delete(request, badge_id):
    if request.method == "POST":
        obj = get_object_or_404(Badge, id=badge_id)
        obj.delete()
        messages.success(request, "Badge deleted.")
    return redirect("/adminpanel/badges/")

@staff_required
def challenges_list(request):
    items = Challenge.objects.order_by("-id")
    return render(request, "adminpanel/challenges_list.html", {"items": items})

@staff_required
def challenge_create(request):
    form = ChallengeForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Challenge added.")
        return redirect("/adminpanel/challenges/")
    return render(request, "adminpanel/form.html", {"form": form, "title": "Add Challenge"})

@staff_required
def challenge_edit(request, ch_id):
    obj = get_object_or_404(Challenge, id=ch_id)
    form = ChallengeForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Challenge updated.")
        return redirect("/adminpanel/challenges/")
    return render(request, "adminpanel/form.html", {"form": form, "title": "Edit Challenge"})

@staff_required
def challenge_delete(request, ch_id):
    if request.method == "POST":
        obj = get_object_or_404(Challenge, id=ch_id)
        obj.delete()
        messages.success(request, "Challenge deleted.")
    return redirect("/adminpanel/challenges/")
