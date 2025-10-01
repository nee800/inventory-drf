from django.urls import path
from .views import PurchaseListView, PurchaseCreateView, PurchaseUpdateView, PurchaseDeleteView

urlpatterns = [
    path('', PurchaseListView.as_view(), name='purchase-list'),
    path('add/', PurchaseCreateView.as_view(), name='purchase-add'),
    path('<int:pk>/edit/', PurchaseUpdateView.as_view(), name='purchase-edit'),
    path('<int:pk>/delete/', PurchaseDeleteView.as_view(), name='purchase-delete'),
]