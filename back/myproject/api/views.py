from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics
from .serializers import userSerializer, noteSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Note
from rest_framework.response import Response


class createUserView(generics.CreateAPIView):
    serializer_class = userSerializer
    queryset = User.objects.all()
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            print("Serializer errors:", serializer.errors)
            return Response("serializer error")
        user = serializer.save()

        return Response("messageUser created")


class createNoteView(generics.ListCreateAPIView):
    serializer_class = noteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Note.objects.filter(author=user)

    def perform_create(self, serializer):
        if serializer.is_valid:
            serializer.save(author=self.request.user)
        else:
            print(serializer.errors)


class deleteNoteView(generics.DestroyAPIView):
    serializer_class = noteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Note.objects.filter(author=user)
