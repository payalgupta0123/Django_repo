from django.contrib import admin

# Register your models here.
from .models import TaskModel
#create the structure for the data
class TaskAdmin(admin.ModelAdmin):
    list_display=['id', 'title', 'desc','read']
    list_display_links=['title']
    ordering=['id']
admin.site.register(TaskModel, TaskAdmin)