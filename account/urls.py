from django.urls import path
from django.contrib.auth import views as auth_views
from .views import CustomLoginView, dashboard

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='registration/logout.html'), name='logout'),
    path('', dashboard, name='dashboard'),
]
