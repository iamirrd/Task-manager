from rest_framework.viewsets import ModelViewSet
from .models import Project, Task, Comment
from .serializers import ProjectSerializer, TaskSerializer, CommentSerializer , UserSerializer
from django_filters.rest_framework import DjangoFilterBackend 
from rest_framework.filters import SearchFilter
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwnerOrReadOnly
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework.generics import CreateAPIView



class ProjectViewSet(ModelViewSet):
    queryset             = Project.objects.all()
    serializer_class     = ProjectSerializer
    permission_classes   = [IsAuthenticated , IsOwnerOrReadOnly]
    filter_backends      = [DjangoFilterBackend , SearchFilter]
    filterset_fields     = ['created_at' , 'created_by' ]
    search_fields        = ['name' , 'description']

class TaskViewSet(ModelViewSet):
    queryset             = Task.objects.all()
    serializer_class     = TaskSerializer
    permission_classes   = [IsAuthenticated , IsOwnerOrReadOnly]
    filter_backends      = [DjangoFilterBackend , SearchFilter]
    filterset_fields     = ['created_at' , 'project' , 'status' , 'priority' , 'assigned_to']
    search_fields        = ['name' , 'description'] 

class CommentViewSet(ModelViewSet):
    queryset             = Comment.objects.all()
    serializer_class     = CommentSerializer
    permission_classes   =  [IsAuthenticated , IsOwnerOrReadOnly]
    filter_backends      = [DjangoFilterBackend , SearchFilter]
    filterset_fields     = ['created_at' , 'task' , 'user']
    search_fields        = ['text']
    
class UserViewSet(ModelViewSet):
    queryset             = User.objects.all()
    serializer_class     = UserSerializer
    permission_classes   = [IsAuthenticated , IsOwnerOrReadOnly]
    filter_backends      = [DjangoFilterBackend , SearchFilter]
    filterset_fields     = ['username' , 'email' , 'first_name' , 'last_name']
    search_fields        = ['username' , 'email' , 'first_name' , 'last_name']  
    
class RegisterAPIView(APIView):
    def post(self , request):
        serializer       = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


    