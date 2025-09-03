from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User,Group

admin.site.unregister(User)
admin.site.unregister(Group)

class CustomUser(UserAdmin):
    def get_form(self,request,obj=None,**kwargs):
        form=super().get_form(request,obj,**kwargs)
        if request.user.is_superuser:
            form.base_fields['is_superuser'].disabled=True
            form.base_fields['username'].disabled=True
        return form
    
admin.site.register(User,CustomUser)
            