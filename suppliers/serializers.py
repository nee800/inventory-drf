from rest_framework import serializers
from .models import Supplier

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = '__all__'

    # Optional: validate GSTIN format
    def validate_gstin(self, value):
        if len(value) != 15:
            raise serializers.ValidationError("GSTIN must be 15 characters")
        return value
