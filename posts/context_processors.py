from .models import Categories
from django.urls import reverse
def categories(request):
    categories=Categories.objects.all()
    return {"categories":categories}

def search_logic(request):
    url=reverse("search_all")
    if request.resolver_match:
        url_name = request.resolver_match.url_name
        if url_name == "postbycategory" or url_name == "search_in_category":
            category = request.resolver_match.kwargs.get("category")
            if category:
                url = reverse("search_in_category", kwargs={"category": category})
    return {"search_action":url}