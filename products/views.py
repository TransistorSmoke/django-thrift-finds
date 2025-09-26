from django.shortcuts import render, redirect
from . models import Product
# from . forms import CreateProductForm
from django.views.generic import CreateView, ListView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django import forms

# FUNCTION-BASED VIEWS
# --------------------
# def products(request):
#     products = Product.objects.all()
#     return render(request, 'products/products.html', {"products" : products})



# def add_product(request):
#     if request.method == 'POST':
#         form = CreateProductForm(request.POST)

#         if form.is_valid:
#             form_data = form.cleaned_data

#             new_product = Product(
#                 name = form_data["name"],
#                 description = form_data["description"],
#                 buying_price = form_data["buying_price"],
#                 date_purchased = form_data["date_purchased"],
#                 image = form_data["image"],
#                 selling_price = form_data["selling_price"],
#                 condition = form_data["condition"]
#             )

#             new_product.save()
#             return redirect("products/products.html")
#     else:
#         form = CreateProductForm()
#     return render(request, "products/add_product.html", {"form": form})


# Created reusable method to change input type of date_purchased and date_sold into a datepicker
class DateInputWidgetMixin:
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["date_purchased"].widget = forms.DateInput(attrs={"type": "date"})
        form.fields["date_sold"].widget = forms.DateInput(attrs={"type": "date"})
        return form

class ProductListView(ListView):
    template_name = 'products/products.html'
    model = Product
    context_object_name = "products"

class ProductCreateView(DateInputWidgetMixin, CreateView):
    template_name = "products/add_product.html"
    model = Product
    fields = [
        "name",
        "description",
        "buying_price",
        "date_purchased",
        "image",
        "selling_price",
        "date_sold",
        "stock",
        "status",
        "condition"
    ]
    success_url = reverse_lazy("products/products.html")

class ProductUpdateView(DateInputWidgetMixin, UpdateView):
    template_name = "products/update_product.html"
    model = Product
    fields = [
        "name",
        "description",
        "buying_price",
        "date_purchased",
        "image",
        "selling_price",
        "date_sold",
        "stock",
        "status",
        "condition"
    ]
    success_url = reverse_lazy("products/products.html")
    context_object_name = "products"


class ProductDeleteView(DeleteView):
    template_name = "products/delete_product.html"
    model = Product
    success_url = reverse_lazy("products/products.html")
    context_object_name = "products"