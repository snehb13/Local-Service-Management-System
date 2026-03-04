from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .decorators import role_required

# Create your views here.
#@login_required(login_url="login") #check in core.urls.py login name should exist..
@role_required(allowed_roles=["admin"]) #check in core.urls.py login name should exist..
def adminDashboardView(request):
    return render(request,"service/admin/admin_dashboard.html")

#@login_required(login_url="login")
@role_required(allowed_roles=["user"]) #check in core.urls.py login name should exist.. 
def userDashboardView(request):
    return render(request,"service/user/user_dashboard.html")

#@login_required(login_url="login")
@role_required(allowed_roles=["service provider"]) #check in core.urls.py login name should exist.. 
def serviceProviderDashboardView(request):
    return render(request,"service/service provider/service_provider_dashboard.html")