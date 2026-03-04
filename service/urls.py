from django.urls import path
from . import views

urlpatterns = [
    path("admin/",views.adminDashboardView,name="admin_dashboard"),
    path("user/",views.userDashboardView,name="user_dashboard"),
    path("service_provider/",views.serviceProviderDashboardView,name="service_provider_dashboard")
]