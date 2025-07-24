from django.contrib import admin
from .models import Employee,Manager

def changedept(modeladmin,request,queryset):
    queryset.update(dept=10)
    
class Properties(admin.ModelAdmin):
    list_display=('empname','empvalue','dept','emploc',)
    list_filter=('dept','empvalue',)
    list_editable=('emploc',)
    list_display_links=('dept',)
    exclude=('emploc','dept',)
    search_fields=('dept',)
    
    actions=[changedept]
    


admin.site.register(Employee,Properties,)
admin.site.register(Manager)
    
