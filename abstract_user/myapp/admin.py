from django.contrib import admin
from .models import Student,CustomUser
from django.contrib.auth.admin import UserAdmin
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=['name','type_user']

admin.site.register(CustomUser)
    
