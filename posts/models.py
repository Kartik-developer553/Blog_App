from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Categories(models.Model):
    name=models.CharField(max_length=10)
    def __str__(self):
        return self.name
        
class Posts(models.Model):
    post_title=models.CharField(max_length=100)
    post_description=models.TextField()
    post_category=models.ForeignKey(Categories,on_delete=models.CASCADE)
    post_created=models.DateTimeField(auto_now_add=True)
    post_updated=models.DateTimeField(auto_now=True)

class Comments(models.Model):
    text=models.TextField()
    post=models.ForeignKey(Posts,on_delete=models.CASCADE,related_name="comments")
    author=models.ForeignKey(User,on_delete=models.CASCADE,related_name="User_comments")