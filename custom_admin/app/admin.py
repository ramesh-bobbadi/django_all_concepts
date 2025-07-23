from django.contrib import admin
from .models import Employee,Manager
# Register your models here.


class Moduleinline(admin.TabularInline):
    model=Manager

def make_free(modeladmin, request, queryset):
    queryset.update(dept=0)
    
def changeloc(modeladmin,request,queryset):
    queryset.update(emploc='chukkapalli')


class PropertiesEmp(admin.ModelAdmin):
    list_display=('empname','empvalue','dept','emploc',)
    list_filter=('dept','empvalue',)
    search_fields=('dept',)    
    ordering=('-dept',)
    readonly_fields=('dept',)
    list_editable=('dept','emploc',)
    readonly_fields=('empname',)
    fieldsets=(('basic info',{'fields':('dept','emploc')}),)
    # inlines=[Moduleinline]
    actions=[make_free,changeloc]
    list_display_links=('empvalue',)
    



    
admin.site.register(Employee,PropertiesEmp)
admin.site.register(Manager)