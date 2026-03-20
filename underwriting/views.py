from django.shortcuts import render
from .models import LoanApplication
import json
from django.core.serializers.json import DjangoJSONEncoder

def index(request):
    apps = list(LoanApplication.objects.all().values())
    apps_json = json.dumps(apps, cls=DjangoJSONEncoder)
    return render(request, 'underwriting/index.html', {'apps_json': apps_json})