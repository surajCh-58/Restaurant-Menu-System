from django import forms
from .models import *
class MenuForm(forms.ModelForm):
    class Meta:
        model=MenuItem
        fields=['name','category','description','price','is_veg']
        labels={
            'name':'Enter Product Name',
            'category':'Enter Category',
            'price':'Enter Price',
            'is_veg':'Select Type'
        }
        widgets={
            'name':forms.TextInput(attrs={'palceholder':'Enter name'}),
            'description':forms.Textarea(attrs={'placeholder':'Enter description'}),
            'category':forms.Select(),
            'is_veg': forms.RadioSelect(choices=[(True, 'Veg'), (False, 'Non-Veg')])
        }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        self.fields['category'].empty_label="--Select Category--"
        common_class="form-control"
        for field in self.fields.values():
            field.widget.attrs.update({'class':common_class})