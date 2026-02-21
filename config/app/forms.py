from dataclasses import field, fields
from turtle import title

from django import forms

from .models import Service, Mechanic,ServiceCategory


class CategoryServiceForm(forms.ModelForm):
    class Meta:
        model = ServiceCategory
        fields = '__all__'


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'style_category_servis'
            }),
            'description': forms.Textarea(attrs={
                'class': 'style_category_servis'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'style_category_servis'
            }),
            'duration': forms.TextInput(attrs={
                'class': 'style_category_servis'
            }),'category': forms.TextInput(attrs={
                'class': 'style_category_servis'
            }),
            'mechanic': forms.TextInput(attrs={
                'class': 'style_category_servis'
            }),

        }



class MechanicForm(forms.ModelForm):
    class Meta:
        model = Mechanic
        fields = '__all__'
        exclude = ['views']
        widgets = {
            'firstname': forms.TextInput(attrs={
                'class': 'style_mechanic'
            }),

            'lastname': forms.TextInput(attrs={
                'class': 'style_mechanic'
            }),

            'experince_year': forms.TextInput(attrs={
                'class': 'style_mechanic'
            }),

            'phone_number': forms.TextInput(attrs={
                'class': 'style_mechanic'
            }),

            'is_active': forms.TextInput(attrs={
                'class': 'style_mechanic'
            })    
        }

