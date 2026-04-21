from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import TemplateView

# Create your views here.
def home_page_view(request):
    context = {
        "inventory_list": ["item1", "item2", "item3"],
        "greeting": "Thank you for visiting my website!",
    }
    return render(request, "pages/home.html", context)

class AboutPageView(TemplateView):
    template_name = "pages/about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["contact_address"] = "123 Main St, Anytown, USA"
        context["phone_number"] = "555-123-4567"
        return context