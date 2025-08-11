from django.contrib import admin

# Register your models here.
from crudApp.models import Student

class StudenAdmin(admin.ModelAdmin):
    list=['sno','sname','sclass','saddress']
    
admin.site.register(Student,StudenAdmin)