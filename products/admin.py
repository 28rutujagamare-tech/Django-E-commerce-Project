
from django.contrib import admin
from django import forms
from .models import Product, Size,Order,CustomerProfile

admin.site.register(CustomerProfile)
admin.site.register(Size)
admin.site.register(Order)

class ProductsAdminForm(forms.ModelForm):
    size = forms.ModelMultipleChoiceField(
        queryset=Size.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    class Meta:
        model = Product
        fields = '__all__'


@admin.register(Product)
class ProductsAdmin(admin.ModelAdmin):
    form = ProductsAdminForm
