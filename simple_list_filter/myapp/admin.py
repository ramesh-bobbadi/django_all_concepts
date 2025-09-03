from django.contrib import admin
from .models import DataCard

class CustomFilter(admin.SimpleListFilter):
    title='Eligible_Candidates'
    parameter_name='eligible'
    
    def lookups(self, request, model_admin):
        return [
            ('eligible','eligible'),
            ('not_eligible','not_eligible')
        ]
    
    def queryset(self, request, queryset):
        if self.value() == 'eligible':
            return queryset.filter(student_marks__gt=50)
        if self.value() == 'not_eligible':
            return queryset.filter(student_marks__lt=60)
        
@admin.register(DataCard)
class DataCardAdmin(admin.ModelAdmin):
    list_display=['student_name','student_marks','student_branch',]
    list_filter=('student_marks',CustomFilter,)
    
