from django.shortcuts import render
from django.http import HttpResponse
from django.views import View


class MainPageView(View):
    def get(self, request):
        data = {
            "title": "MUROVKA SITE",
            "slovo": 52
        }
        return render(request, "index.html", context=data)

class AboutPageView(View):
    def get(self, request) -> HttpResponse:
        return HttpResponse('About us page')
    