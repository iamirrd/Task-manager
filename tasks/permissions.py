from rest_framework import permissions


    
class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        
        if request.user.is_anonymous:
            return False
        
        if request.method in permissions.SAFE_METHODS:
            return True
        
        if   hasattr(obj, 'created_by'):
            return obj.created_by == request.user
        
        elif hasattr(obj, 'user'):
            return obj.user == request.user
        
        return False
    
        