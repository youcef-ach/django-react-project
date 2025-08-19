from django.http import HttpResponse, JsonResponse
from django.views import View
from rest_framework import serializers


class mySerializer(serializers.Serializer):
    name = serializers.CharField()


class testView(View):

    def get(self, request):
        my_data = {"name": "youcef"}
        cleaned_data = mySerializer(data=my_data)
        if cleaned_data.is_valid():
            return JsonResponse(cleaned_data.validated_data)

    def post(self, request):
        return HttpResponse(" post test ")
