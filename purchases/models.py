from django.db import models

# Create your models here.

from suppliers.models import Supplier

class PurchaseEntry(models.Model):
    invoice_no = models.CharField(max_length=100, unique=True)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    date = models.DateField()
    amount = models.FloatField()

    def __str__(self):
        return self.invoice_no