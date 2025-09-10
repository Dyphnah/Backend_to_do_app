from django.contrib import admin
from .models import Project, Status, SubTask, Comment

admin.site.register(Project)
admin.site.register(Status)
admin.site.register(SubTask)
admin.site.register(Comment)
