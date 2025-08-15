from rest_framework import generics
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .models import Post
from .serializers import PostSerializer
from .permissions import IsAuthorOrReadOnly

# Create your views here.

class PostListCreateAPIView(generics.ListCreateAPIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsAuthorOrReadOnly]
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)



class PostRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsAuthorOrReadOnly]
    queryset = Post.objects.all()
    serializer_class = PostSerializer


'''
The authentication step confirms who the user is using their token, 
and the permission step checks what that authenticated user is allowed to do. 
The queryset is what the API view uses to fetch data from the database when 
it needs to list posts. For example, when someone makes a GET request, this is the data that's retrieved.
The serializer is what translates between Python objects (like your Post model) and data formats that APIs 
use, like JSON. It works in both directions: It translates data from the database into a format the API can 
send out (e.g., when you list posts). It translates data received from the API (like a JSON request to 
create a new post) into a format that can be saved to the database. 
The perform_create method overrides the default save process. 
It's purpose is to automatically add the currently logged-in user (self.request.user) as the author of the new 
post before saving it. This is a crucial step to ensure the author field is correctly populated.
The PostRetrieveUpdateDestroyAPIView class uses a single, powerful generic view from DRF to handle all 
three common actions for a single object: GET (Retrieve), PUT/PATCH (Update), and DELETE (Destroy).
Unlike the ListCreate view, this one doesn't need to define perform_create 
because it's not for creating new posts; its job is to handle existing ones.
'''