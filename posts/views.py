from django.shortcuts import render
from django.shortcuts import get_object_or_404
from.models import  Posts,Categories
from .form import PostForm,CommentForm 
from django.shortcuts import redirect
from django.http import HttpResponse
from django.core.paginator import Paginator
from django.db.models import Q
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.views.generic.edit import FormMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

class AllPost(ListView):
    model=Posts
    context_object_name="posts"
    template_name="allpost_category_search.html"
    paginate_by=4
    ordering=["-id"]
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context["title"]="All-Posts"
        context["pagination"]=True
        return context
    
class CategoriesPost(LoginRequiredMixin,ListView):
    model=Posts
    context_object_name="posts"
    template_name="allpost_category_search.html"
    paginate_by=3
    ordering=["-id"]
    login_url=reverse_lazy("login")
    def get_queryset(self):
        self.category=self.kwargs.get("category")
        posts=Posts.objects.filter(post_category__name__iexact = self.category)
        return posts
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"]=f"Posts in {self.category}"
        context["pagination"]=True
        return context

class SinglePost(LoginRequiredMixin,FormMixin,DetailView): # here check 
    model=Posts
    template_name="single.html"
    context_object_name="post"
    form_class=CommentForm
    login_url=reverse_lazy("login")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"]=self.get_form()
        return context
    
    def post(self, request, *args, **kwargs):
        self.object=self.get_object()
        form=self.get_form()
        if form.is_valid():
            comment=form.save(commit=False)
            comment.post=self.object
            comment.author=request.user
            comment.save()
            return self.form_valid(form)
        else:
            return self.form_invalid(form)

    def get_success_url(self):
        return reverse_lazy("single_post",kwargs={"pk":self.object.pk}) # here check 
    
class CreatePost(LoginRequiredMixin,CreateView):
    model=Posts
    template_name="create_update.html"
    success_url=reverse_lazy("allpost")
    form_class=PostForm
    login_url=reverse_lazy("login")
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        context["title"]="Create Post"
        context["button"]="Create"
        return context

class UpdatePost(LoginRequiredMixin,UpdateView):
    model=Posts
    template_name="create_update.html"
    success_url=reverse_lazy("allpost")
    form_class=PostForm
    login_url=reverse_lazy("login")
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        context["title"]="Update Post"
        context["button"]="Update"
        return context
    
class DeletePost(LoginRequiredMixin,DeleteView):
    model=Posts
    template_name="delete.html"
    success_url=reverse_lazy("allpost")
    context_object_name="post"
    login_url=reverse_lazy("login")

class SearchResults(ListView):
    model=Posts
    context_object_name="posts"
    template_name="allpost_category_search.html"

    def get_queryset(self):
        query = self.request.GET.get("query", "").strip()
        category = self.kwargs.get("category")   # from URL
        posts = Posts.objects.all()

        if category:
            posts = posts.filter(post_category__name__iexact=category)

        if query:
            posts = posts.filter(Q(post_title__icontains=query) | Q(post_description__icontains=query))
        return posts
    

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get("query", "").strip()
        category = self.kwargs.get("category")

        if query and category:
            title = f"{query} posts in {category}"
        elif query:
            title = f"{query} posts"
        elif category:
            title = f"Posts in {category}"
        else:
            title = "All posts"

        context["title"] = title
        context["query"] = query
        return context
