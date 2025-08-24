from django import forms
from django.core.exceptions import ValidationError
from .models import Posts,Comments

class PostForm(forms.ModelForm):
    class Meta:
        model=Posts
        fields = ['post_title', 'post_description', 'post_category']
        labels={
            "post_title":"Title",
            "post_description":"Description",
            "post_category":"Select Category"
        }
        widgets={
            "post_title":forms.TextInput(attrs={"placeholder":"Title for you post","class":"px-2 py-1 outline-none border border-gray-300 rounded-lg w-full"}),
            "post_description":forms.Textarea(attrs={"placeholder":"Describe your post","class":"px-2 py-1 outline-none border border-gray-300 rounded-lg w-full","cols":30,"rows":4}),
            "post_category":forms.RadioSelect()
        }
    # validation for the form is 
    
    def clean_post_title(self):
        title=self.cleaned_data.get("post_title")
        if len(title) <5:
            return ValidationError("Your title is too short")
        return title.capitalize()
    
    def clean_post_description(self):
        description=self.cleaned_data.get("post_description")
        word_count=len(description.split())
        if word_count <10 or word_count>100:
            return ValidationError("description must be between 10 and 100 words")
        return description.capitalize()
class CommentForm(forms.ModelForm):
    class Meta:
        model=Comments
        fields=["text"]
        labels={
            "text":"ADD comment"
        }
        widgets={
            "text":forms.Textarea(attrs={"placeholder":"Comment Here","cols":60,"rows":4, "class":"px-2 py-1 outline-none border border-gray-300 rounded-lg"})
        }