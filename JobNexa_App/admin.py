from django.contrib import admin
from .models import Customer, JobNotification, JobApplication
# Register your models here.
admin.site.register(Customer)
admin.site.register(JobNotification)
admin.site.register(JobApplication)