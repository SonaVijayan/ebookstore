# customer/forms.py

from django import forms
from account.models import *

class ShippingForm(forms.Form):
    address = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control'}), required=True, label='Shipping Address')
    delivery_type = forms.ChoiceField(
        choices=[('standard', 'Standard'), ('express', 'Express')],
        widget=forms.Select(attrs={'class': 'form-control'}), required=True
    )
    phone_number = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        required=True,
        label='Phone Number'
    )

class ProductReviewForm(forms.ModelForm):
    class Meta:
        model = ProductReview
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5, 'step': 1}),
            'comment': forms.Textarea(attrs={'rows': 4, 'cols':50}),
        }
     
