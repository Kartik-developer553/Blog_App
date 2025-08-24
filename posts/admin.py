from django.contrib import admin
from .models import Posts,Categories,Comments
# Register your models here.
class PostsAdmin(admin.ModelAdmin):
    list_display=["id","post_title","post_created","post_updated"]
    list_display_links=["id","post_title"]
    list_filter=["post_created"]
    search_fields=["post_title"]
admin.site.register(Posts,PostsAdmin)
class CategoryAdmin(admin.ModelAdmin):
    list_display=["id","name"]
    list_display_links=["id"]
admin.site.register(Categories,CategoryAdmin)
admin.site.register(Comments)