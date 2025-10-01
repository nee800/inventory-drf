from django.urls import path
from .views import (
    SupplierListView, SupplierCreateView,
    SupplierUpdateView, SupplierDeleteView
)

urlpatterns = [
    path('', SupplierListView.as_view(), name='supplier-list'),
    path('add/', SupplierCreateView.as_view(), name='supplier-add'),
    path('edit/<int:pk>/', SupplierUpdateView.as_view(), name='supplier-edit'),
    path('delete/<int:pk>/', SupplierDeleteView.as_view(), name='supplier-delete'),
]