from django.urls import path
from . import views
urlpatterns = [
    path("get/<str:category>/",views.CategoriesPost.as_view(),name="postbycategory"),
    path("<int:pk>/",views.SinglePost.as_view(),name="single_post"),
    path("create/",views.CreatePost.as_view(),name="create-post"),
    path("update/<int:pk>",views.UpdatePost.as_view(),name="updatepost"),
    path("delete/<int:pk>",views.DeletePost.as_view(),name="deletpost"),
    path("search/",views.SearchResults.as_view(),name="search_all"),
    path("search/category/<str:category>",views.SearchResults.as_view(),name="search_in_category")
]