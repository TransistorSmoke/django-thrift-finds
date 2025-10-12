from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from .forms import LoginForm
from django.contrib.auth import get_user_model
from products.models import Product

@login_required
def dashboard(request):
    User = get_user_model()
    all_users = User.objects.all();
    all_available_items = Product.objects.filter(status=Product.Status.AVAILABLE).filter(creator=request.user)
    context = {
        'users': all_users,
        'available_items': all_available_items,
    }

    # return render(request, 'account/dashboard.html', { 'section': 'dashboard'})
    return render(request, 'account/dashboard.html', context)

class CustomLoginView(LoginView):
    form_class = LoginForm

