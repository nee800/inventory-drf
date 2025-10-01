from rest_framework import serializers
from .models import PurchaseEntry
from suppliers.models import Supplier
from django.utils import timezone

class PurchaseEntrySerializer(serializers.ModelSerializer):
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)  # Bonus: show name

    class Meta:
        model = PurchaseEntry
        fields = ['id', 'invoice_no', 'supplier', 'supplier_name', 'date', 'amount']

    def validate_invoice_no(self, value):
        if PurchaseEntry.objects.filter(invoice_no=value).exists():
            raise serializers.ValidationError("Invoice number must be unique")
        return value

    def validate_date(self, value):
        if value > timezone.now().date():
            raise serializers.ValidationError("Date cannot be in the future")
        return value

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be positive")
        return value
