from django import forms
from django.db import models

class CreateProductForm(forms.Form):
    class Status(models.TextChoices):
        AVAILABLE = 'AV', 'Available'
        SOLD = 'SD', 'Sold'

    class Condition(models.TextChoices):
        NEW = 'NW', 'New'
        LIKE_NEW = 'LN', 'Like New'
        USED = 'UD', 'Used'


    name = forms.CharField(max_length=250)
    description = forms.CharField(widget=forms.Textarea)
    buying_price = forms.CharField(widget=forms.NumberInput)
    date_purchased = forms.CharField(widget=forms.DateInput)
    image = forms.FileField(label='Upload product image', widget=forms.ClearableFileInput)
    selling_price = forms.CharField(widget=forms.NumberInput)
    condition = forms.ChoiceField(choices=Condition)