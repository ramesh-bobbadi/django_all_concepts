from django.contrib import admin
from .models import Student,Course
from django.http import HttpResponseRedirect
from django.urls import reverse

def ChangeName(modeladmin,request,queryset):        # this is normal action 
    queryset.update(stuname='staff')

@admin.action(description='Change the Course')     #this is gives action descriptionas in action bar 
def ChangeCourse(modeladmin,request,queryset):
    a=queryset.all()
    modeladmin.message_user(request,f"succesesfully changed to datascience{a}")  #the modeladmin.message_user give succesesfully message in admin
    
    
class StudentAdmin(admin.ModelAdmin):               
    list_display=('stuname','sturoll','course',)
    
    @admin.action(description='change the student rollnumber')    #used for add action description in admin
    def ChangeRollnumber(self,request,queryset):
        queryset.update(sturoll='11')
        self.message_user(request,f'the sturoll number set to 11 succesesfully')
        
    def showsuccsesfullpage(self,request,queryset):          #action for go to our own succefull page or what ever you show when you click the action in admin
        return HttpResponseRedirect(reverse('studentpage'))
    
    actions=[ChangeName,ChangeRollnumber,showsuccsesfullpage]       #used run the multiple actions
    
     
class CourseAdmin(admin.ModelAdmin):
    list_display=['coursename','courseid']
    actions=[ChangeCourse]
    

    
admin.site.register(Student,StudentAdmin)  #first parameter is table name and second perameter is class for table action in admin 
admin.site.register(Course,CourseAdmin)
