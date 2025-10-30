from django.urls import path
from . views import ProductDetailView, ProductListView, ProductCreateView, ProductUpdateView, ProductDeleteView, product_inventory

urlpatterns = [
    # path('', products, name='products'),
    # path('products/add/', add_product, name='add')

    path('', ProductListView.as_view(), name="products"),
    path('add/', ProductCreateView.as_view(), name="add_product"),
    path('<int:pk>/update/', ProductUpdateView.as_view(), name="update_product"),
    path('<int:pk>/delete/', ProductDeleteView.as_view(), name="delete_product"),
    path('inventory/', product_inventory, name="product_inventory"),
    path('<slug:slug>/', ProductDetailView.as_view(), name="product-detail"),
]
