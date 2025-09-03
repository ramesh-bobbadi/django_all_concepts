from django.contrib import admin
from .models import Student,LoginId



class LoginIdInline(admin.TabularInline):
    model=LoginId
    extra=1
    
class ExtraLoginid(admin.TabularInline):
    model=LoginId
    extra=1

class StudentAdmin(admin.ModelAdmin):
     list_display=['name','branch']
     inlines=[LoginIdInline,ExtraLoginid]
     
admin.site.register(Student,StudentAdmin)
