from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import password_validation
from django import forms






class LoginForm(forms.Form):
    username=forms.CharField(max_length=100,widget=forms.TextInput(attrs={'class': 'form-control'}))
    password=forms.CharField(max_length=100,widget=forms.PasswordInput(attrs={'class': 'form-control'}))

class RegForm(UserCreationForm):
    label1=("Password")
    label2=("Password confirmation")
    password1 = forms.CharField(
            label=label1,
            required=False,
            strip=False,
            widget=forms.PasswordInput(attrs={"autocomplete": "new-password",'class': 'form-control'}),
            help_text=password_validation.password_validators_help_text_html(),
        )
    password2 = forms.CharField(
            label=label2,
            required=False,
            widget=forms.PasswordInput(attrs={"autocomplete": "new-password",'class': 'form-control'}),
            strip=False,
            help_text=("Enter the same password as before, for verification."),
        )
    class Meta:
        model=User
        fields=['first_name','last_name','email','username','password1','password2']
        widgets={
            "first_name":forms.TextInput(attrs={'class': 'form-control'}),
            "last_name":forms.TextInput(attrs={'class': 'form-control'}),
            "email":forms.TextInput(attrs={"class":"form-control"}),
            "username":forms.TextInput(attrs={"class":"form-control"}),
        }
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