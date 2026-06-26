from rest_framework import serializers
from .models import Project, Task, Comment
from django.contrib.auth.models import User


class ProjectSerializer(serializers.ModelSerializer):
    created_by           = serializers.PrimaryKeyRelatedField(queryset=User.objects.all() , required=True)
    created_by_username  = serializers.StringRelatedField(read_only=True , source='created_by')
    
    class Meta:
        model            = Project
        fields           = '__all__'
        read_only_fields = ('created_at',)

class TaskSerializer(serializers.ModelSerializer):
    created_by_username  = serializers.StringRelatedField(source='created_by', read_only=True)
    assigned_to_username = serializers.StringRelatedField(source='assigned_to', read_only=True)
    
    class Meta:
        model            = Task
        fields           = '__all__'
        read_only_fields = ('created_at', 'created_by', 'updated_at' , 'assigned_to')

class CommentSerializer(serializers.ModelSerializer):
    user_username = serializers.StringRelatedField(source='user', read_only=True)
    
    class Meta:
        model            = Comment
        fields           = '__all__'
        read_only_fields = ('created_at',)
        
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model            = User 
        fields           = ('id' , 'username' , 'email' , 'first_name' , 'last_name' , 'password')
        extra_kwargs     = {
            'email'      : {'required' : False , 'allow_blank' : True} ,
            'first_name' : {'required' : False , 'allow_blank' : True} ,
            'last_name'  : {'required' : False , 'allow_blank' : True} ,
        }
        
    def create(self , validated_data):
        password = validated_data.pop('password')
        
        user = User.objects.create_user(
            username     = validated_data['username'] ,
            email        = validated_data['email'] ,
            first_name   = validated_data['first_name'] ,
            last_name    = validated_data['last_name'] ,
            password     = password 
        )
        return user
