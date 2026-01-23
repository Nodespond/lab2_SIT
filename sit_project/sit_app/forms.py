from django import forms
from .models import Sale

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = [
            'sale_date',
            'order_quantity',
            'unit_cost',
            'unit_price',
            'state',
            'customer_segment',
            'product',
        ]
        widgets = {
            'sale_date': forms.DateInput(attrs={'type': 'date'}),
            'order_quantity': forms.NumberInput(attrs={'min': 1}),
            'unit_cost': forms.NumberInput(attrs={'step': '0.01'}),
            'unit_price': forms.NumberInput(attrs={'step': '0.01'}),
        }