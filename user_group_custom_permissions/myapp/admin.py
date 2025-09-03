from django.contrib import admin
from .models import Student
from django.contrib.auth.admin import UserAdmin,GroupAdmin
from django.contrib.auth.models import User,Group

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=['name','user']

admin.site.unregister(User)
admin.site.unregister(Group)

@admin.register(User)
class UserAdmin(UserAdmin):
    def get_form(self,request,obj=None,**kwargs):
        form=super().get_form(request,obj,**kwargs)
        if request.user.is_superuser:
            form.base_fields['username'].disabled=True
        return form
    
@admin.register(Group)
class GroupAdmin(GroupAdmin):
    def get_form(self,request,obj=None,**kwargs):
        form=super().get_form(request,obj,**kwargs)
        if request.user.is_staff:
            form.base_fields['name'].disabled=True
        return form
    

    
    