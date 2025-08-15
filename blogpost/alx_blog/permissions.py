from rest_framework.permissions import BasePermission

class IsAuthorOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return True
        return obj.author == request.user
    
'''
The code does a two-part check:

Read-Only Access: It first checks if the HTTP request method is one of the "safe" or "read-only" methods: 
GET, HEAD, or OPTIONS. If it is, it returns True, allowing the request to proceed. This means anyone can view the data.

Edit/Delete Access: If the request method is anything else (like POST, PUT, PATCH, or DELETE), 
the code moves to the second line. 
Here, it checks if the author field of the object (obj) is the same as the authenticated user 
making the request (request.user). This ensures that only the author of a specific post can modify or delete it.

'''