from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.db.models import Avg
from .forms import CarbonLogForm
from .models import CarbonLog
from .utils import calculate_co2, eco_points_from_co2

@login_required
def carbon_home(request):
    form = CarbonLogForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.user = request.user
        obj.co2_value = calculate_co2(
            obj.transport_mode,
            float(obj.transport_km or 0),
            float(obj.electricity_units or 0),
            obj.waste_level,
            obj.food_type,
        )
        obj.save()

        pts = eco_points_from_co2(obj.co2_value)
        request.user.profile.green_score += pts
        request.user.profile.save()

        messages.success(request, f"Carbon log saved. CO₂ ≈ {obj.co2_value} kg. Eco points +{pts}.")
        return redirect("/carbon/")

    logs = CarbonLog.objects.filter(user=request.user)[:14]
    avg = CarbonLog.objects.filter(user=request.user).aggregate(avg=Avg("co2_value"))["avg"] or 0
    return render(request, "carbon/carbon_home.html", {"form": form, "logs": logs, "avg": round(avg, 2)})
