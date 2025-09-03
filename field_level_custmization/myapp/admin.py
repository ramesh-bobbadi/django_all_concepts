from django.contrib import admin
from .models import StudentInfo
from django import forms
Text='include some text'
   # class StuPropeties(admin.ModelAdmin):
    # fields=['stuname','stuid','stubranch',]     showing the fields in admin
    # fields=['stuname',('stuid','stubranch'),]   if you want to group the fields
    # fieldsets=(
    #    ('Section1',{
    #        'fields':('stuname','stuid',)
    #        }),                                    # when you have a model with many fields.so divided with section wise using the fields set
    #    ('Section2',{
    #        'fields':('stubranch',),
    #        'description':'%s' % Text,
    #        'classes':('collapse',),
    #        }),
        
    # )

class StudentForms(forms.ModelForm):
    class Meta:
        model=StudentInfo
        fields=['stuname','stuid',]
        
    def clean_stuname(self):
        stuname=self.cleaned_data.get('stuname')
        if not stuname.startswith('R'):
            raise forms.ValidationError('name must start with R')
        return stuname
        
    def clean_stuid(self):
        stuid=self.cleaned_data.get('stuid')
        if not stuid == 3:
            raise forms.ValidationError('the studentid must be with in 10')
        return stuid
    
class Studentadmin(admin.ModelAdmin):
    form=StudentForms
admin.site.register(StudentInfo,Studentadmin)
