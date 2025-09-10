from rest_framework import serializers
from todo_api.models import Project, SubTask, Comment, Status


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model =Project
        fields = '__all__'

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model =SubTask
        fields = '__all__'

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model =Comment
        fields = '__all__'

class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model =Status
        fields = '__all__'

