from django.urls import path
from . views import ProductListView, ProductCreateView, ProductUpdateView, ProductDeleteView

urlpatterns = [
    # path('', products, name='products'),
    # path('products/add/', add_product, name='add')

    path('', ProductListView.as_view(), name="products"),
    path('products/add/', ProductCreateView.as_view(), name="add_product"),
    path('products/<int:pk>/update/', ProductUpdateView.as_view(), name="update_product"),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name="delete_product"),
]
