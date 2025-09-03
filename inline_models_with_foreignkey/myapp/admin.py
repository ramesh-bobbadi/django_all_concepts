from django.contrib import admin
from .models import Student, Marksheet, Attendance

class MarksheetInline(admin.TabularInline):  # Table layout
    model = Marksheet
    extra = 1


class AttendanceInline(admin.StackedInline):  # Stacked layout
    model = Attendance
    extra = 2


class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'rollno', 'branch']
    inlines = [MarksheetInline, AttendanceInline]


admin.site.register(Student, StudentAdmin)
