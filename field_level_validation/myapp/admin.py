from django.contrib import admin
from django import forms
from .models import EligibleCondidate

class EligibleForm(forms.ModelForm):
    class Meta():
        model=EligibleCondidate
        fields=['name','age','marks','eligible',]
    def clean_age(self):
        age=self.cleaned_data.get('age')
        if  age<19:
            raise forms.ValidationError("the age must be grater then 19")
        return age
class Eligibleadmin(admin.ModelAdmin):
    form=EligibleForm
    
admin.site.register(EligibleCondidate,Eligibleadmin)
