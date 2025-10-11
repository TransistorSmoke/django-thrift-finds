from django.shortcuts import render, redirect
from . models import Product
# from . forms import CreateProductForm
from django.views.generic import DetailView, CreateView, ListView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django import forms
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import QuerySet
from django.contrib.auth import logout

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


# CLASS-BASED VIEWS
# --------------------

# Created reusable method to change input type of date_purchased and date_sold into a datepicker
class InputWidgetStructureMixin:
    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        # Style all form fields
        for field_name, field in form.fields.items():
            field.widget.attrs.update({'class': 'form-control'})
            field.label_attrs = {'class': 'form-label'}

        # Specific styling for date fields
        form.fields["date_purchased"].widget = forms.DateInput(attrs={"type": "date", "class": "form-control"})
        form.fields["date_sold"].widget = forms.DateInput(attrs={"type": "date", "class": "form-control"})

        # Specific styling for textarea
        form.fields["description"].widget = forms.Textarea(attrs={"class": "form-control", "rows": 3})

        return form

class ProductDetailView(DetailView):
    template_name = "products/product_detail.html"
    model = Product
    context_object_name = "product"
    queryset = Product.objects.all()

    # def get_object(self):
    #     obj = super().get_object()
    #     return obj

# class ProductListView(LoginRequiredMixin, ListView):
class ProductListView(ListView):
    template_name = 'products/products.html'
    model = Product
    context_object_name = "products"

    #  Acquire only the data that you created yourself
    def get_queryset(self) -> QuerySet[any]:
        return Product.objects.filter(creator=self.request.user).order_by("-created")

# class ProductCreateView(DateInputWidgetMixin, LoginRequiredMixin, CreateView):
class ProductCreateView(InputWidgetStructureMixin, CreateView):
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
    success_url = reverse_lazy("products")

    def form_valid(self, form):
        form.instance.creator = self.request.user
        return super().form_valid(form)

# class ProductUpdateView(DateInputWidgetMixin, LoginRequiredMixin, UpdateView):
class ProductUpdateView(InputWidgetStructureMixin, UpdateView):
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
    success_url = reverse_lazy("products")
    context_object_name = "product"

    def test_func(self) -> bool | None:
        return self.request.user == self.get_object().creator

# class ProductDeleteView(LoginRequiredMixin, DeleteView):
class ProductDeleteView(DeleteView):
    template_name = "products/delete_product.html"
    model = Product
    success_url = reverse_lazy("products")
    context_object_name = "product"
