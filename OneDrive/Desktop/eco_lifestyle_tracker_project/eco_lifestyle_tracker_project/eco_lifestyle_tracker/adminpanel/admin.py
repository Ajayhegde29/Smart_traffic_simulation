from django.contrib import admin
from .models import Tip, Badge
from challenges.models import Challenge
from carbon.models import CarbonLog
from challenges.models import UserChallenge

admin.site.register(Tip)
admin.site.register(Badge)
admin.site.register(Challenge)
admin.site.register(CarbonLog)
admin.site.register(UserChallenge)
