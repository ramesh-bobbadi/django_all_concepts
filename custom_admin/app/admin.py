from django.contrib import admin
from .models import Employee,Manager

def changedept(modeladmin,request,queryset):
    queryset.update(dept=30)
    
class Properties(admin.ModelAdmin):
    list_display=('empname','empvalue','dept','emploc',)
    list_filter=('dept','empvalue',)
    list_editable=('emploc',)
    list_display_links=('dept',)
    exclude=('emploc','dept',)
    search_fields=('dept',)
    
    
    actions=[changedept]
    

class MangerPropeties(admin.ModelAdmin):
    list_display=('managername','dept','managerid','managerloc',)
    list_display_links=('dept',)
    list_editable=('managerloc',)
    list_filter=('managerid','managerloc',)
    search_fields=('dept',)
    exclude=('dept','managerid',)
    

    
admin.site.register(Employee,Properties,)
admin.site.register(Manager,MangerPropeties)
    
