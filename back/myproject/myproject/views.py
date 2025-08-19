from django.http import HttpResponse
from django.views import View


class testView(View):

    def get(self, request):
        return HttpResponse(request.COOKIES)

    def post(self, request):
        return HttpResponse(" post test ")
