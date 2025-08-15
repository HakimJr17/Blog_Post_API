from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length = 100)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete = models.CASCADE)
    created_at = models.DateTimeField(auto_now_add = True)

'''
You do not need to define an Author class.

Here's why, and a clarification of your second point:

The ForeignKey Relationship
In the code snippet you provided, author = models.ForeignKey(User, on_delete=models.CASCADE), 
the User is capitalized. In Django, this almost always refers to the built-in User model that comes 
with Django's authentication system.

You are not creating a new Author class. Instead, you're linking your Post model directly to Django's 
existing User model. This is a powerful feature that allows you to easily connect your content to registered 
users of your application, so you don't have to build your own user system from scratch.

Therefore, the database will be fully defined because the Post table will have a column (e.g., author_id) 
that references the primary key of the already-existing auth_user table.
'''