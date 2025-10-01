from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import PurchaseEntry
from suppliers.models import Supplier
from django.utils import timezone

class PurchaseListView(ListView):
    model = PurchaseEntry
    template_name = 'purchases/purchase_list.html'
    context_object_name = 'purchases'

class PurchaseCreateView(CreateView):
    model = PurchaseEntry
    template_name = 'purchases/purchase_form.html'
    fields = ['invoice_no', 'supplier', 'date', 'amount']
    success_url = reverse_lazy('purchase-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Only active suppliers for dropdown
        context['suppliers'] = Supplier.objects.filter(is_active=True)
        context['today'] = timezone.now().date()
        return context

class PurchaseUpdateView(UpdateView):
    model = PurchaseEntry
    template_name = 'purchases/purchase_form.html'
    fields = ['invoice_no', 'supplier', 'date', 'amount']
    success_url = reverse_lazy('purchase-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['suppliers'] = Supplier.objects.filter(is_active=True)
        context['today'] = timezone.now().date()
        return context

class PurchaseDeleteView(DeleteView):
    model = PurchaseEntry
    template_name = 'purchases/purchase_confirm_delete.html'
    success_url = reverse_lazy('purchase-list')
