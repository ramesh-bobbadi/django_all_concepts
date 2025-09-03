from django.db import models

from django.db import models

# Home section - SkillForge introduction or info
class CompanyInfo(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tagline = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.title

# Courses offered by SkillForge
class Course(models.Model):
    course_name = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.CharField(max_length=50)  # Example: '4 weeks'
    level = models.CharField(max_length=50)     # Beginner / Intermediate / Advanced
    price = models.DecimalField(max_digits=8, decimal_places=2)
    instructor = models.CharField(max_length=100)

    def __str__(self):
        return self.course_name

# Contact form messages
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} - {self.email}"
