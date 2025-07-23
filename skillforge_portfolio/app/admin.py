from django.contrib import admin
from .models import CompanyInfo,Course,ContactMessage

admin.site.register(CompanyInfo)
admin.site.register(Course)
admin.site.register(ContactMessage)
