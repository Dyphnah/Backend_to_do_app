# from django.shortcuts import render
# from rest_framework import mixins, generics

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Project, SubTask, Comment, Status
from .serializers import ProjectSerializer, CommentSerializer, TaskSerializer, StatusSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated] 

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated] 

class SubTaskViewSet(viewsets.ModelViewSet):
    queryset = SubTask.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]  

class StatusViewSet(viewsets.ModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer
    permission_classes = [IsAuthenticated]  
