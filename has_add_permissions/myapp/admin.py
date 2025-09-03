from django.contrib import admin
from django.contrib.auth.admin import UserAdmin,GroupAdmin
from django.contrib.auth.models import User,Group
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    def get_form(self, request, obj =None, **kwargs):
        form=super().get_form(request, obj,**kwargs)
        if request.user.is_superuser:
            form.base_fields['name'].disabled=True
            def has_add_permissions():
                return False
        return form
    list_display=['name','type_user']
    
    
class CustomUser(UserAdmin):
    def get_form(self,request,obj=None,**kwrags):
        form=super().get_form(request,obj,**kwrags)
        
        if request.user.is_superuser:
            form.base_fields('is_superuser').disabled=True
            form.base_fields('username').disabled=True
            
        return form
class CustomGroup(GroupAdmin):
    def get_from(self,request,obj=None,**kwrags):
        form=super().get_form(request,obj,**kwrags)
        if request.user.is_superuser:
            form.base_fileds('name').disabled=False
        return form
    



