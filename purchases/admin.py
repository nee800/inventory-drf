from django.contrib import admin
from .models import PurchaseEntry

@admin.register(PurchaseEntry)
class PurchaseEntryAdmin(admin.ModelAdmin):
    list_display = ('id', 'invoice_no', 'supplier', 'date', 'amount')
    list_filter = ('date', 'supplier')
    search_fields = ('invoice_no', 'supplier__name')