from django.db import models
from django.utils import timezone

class Project(models.Model):
    project_name = models.CharField(max_length=30)
    project_details = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    due_date = models.DateField()

    class meta:
        table_name = 'all-projects'
        ordering = 'due_date'

    def __str__(self):
        return self.project_name

class SubTask(models.Model):
    project = models.ForeignKey(Project, related_name="subtasks", on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    details = models.TextField()
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Comment(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="comments")
    text = models.TextField()
    file = models.FileField(upload_to="comments/", null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Comment on {self.project.project_name} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"


class Status(models.Model):
    class LevelOfCompletion(models.TextChoices):
        BACKLOG = 'BR', 'Backlog'
        IN_PROGRESS = 'IN', 'In Progress'
        REVIEW = 'RW', 'Review'
        COMPLETE = 'CT', 'Complete'

    project = models.OneToOneField(Project, related_name="status", on_delete=models.CASCADE)
    level_of_completion = models.CharField(
        max_length=2,
        choices=LevelOfCompletion.choices,
        default=LevelOfCompletion.BACKLOG,
    )

    def __str__(self):
        return f"{self.project.project_name} - {self.get_level_of_completion_display()}"

